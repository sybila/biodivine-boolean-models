"""Migration of SBML metadata from source documents to AEON exports.

``biodivine_aeon`` deliberately exports only the Boolean network.  This module
uses :mod:`biodivine.sbml` and its XML DOM to put the non-network metadata back
into the exported SBML document.  It does not try to preserve structural
attributes such as species IDs, update functions, or regulation signs: those
belong to the transformed AEON model.
"""

from __future__ import annotations

import re
from collections.abc import Mapping

from biodivine import sbml

QUAL_NAMESPACE = "http://www.sbml.org/sbml/level3/version1/qual/version1"
LAYOUT_NAMESPACE = "http://www.sbml.org/sbml/level3/version1/layout/version1"

_METADATA_ATTRIBUTES = ("metaid", "sboTerm", "cboTerm")
_NETWORK_LISTS = ("listOfQualitativeSpecies", "listOfTransitions")


def _attribute(element, local_name, namespace=None):
    """Read an attribute by local name, optionally restricted to a namespace."""
    for name, value in element.attributes.items():
        if name.local_name != local_name:
            continue
        if namespace is None or (
            name.namespace is not None and name.namespace.uri == namespace
        ):
            return value
    return None


def _children(element, local_name):
    return [child for child in element.child_elements() if child.local_name == local_name]


def _items(element, list_name, item_name):
    result = []
    for list_element in _children(element, list_name):
        result.extend(_children(list_element, item_name))
    return result


def _copy_attribute(source, target, local_name, namespace=None):
    source_matches = [
        (name, value)
        for name, value in source.attributes.items()
        if name.local_name == local_name
        and (
            namespace is None
            or (name.namespace is not None and name.namespace.uri == namespace)
        )
    ]
    for name, _ in list(target.attributes.items()):
        if name.local_name == local_name and (
            namespace is None
            or (name.namespace is not None and name.namespace.uri == namespace)
        ):
            target.remove_attribute(name)
    if source_matches:
        name, value = source_matches[0]
        target.set_attribute(name, value)


def _set_attribute(element, local_name, value, namespace):
    """Change an existing namespaced attribute without changing its prefix."""
    for name in list(element.attributes):
        if name.local_name == local_name and name.namespace is not None:
            if name.namespace.uri == namespace:
                element.set_attribute(name, value)
                return True
    return False


def _copy_namespaces(clone):
    """Copy only inherited bindings used by an attached metadata subtree.

    A deep clone retains declarations written on the subtree itself.  Bindings
    inherited from the source root are not retained, however, so inspect the
    cloned names and add just the missing bindings.  Looking at each element's
    scope avoids declaring XHTML or RDF namespaces repeatedly on every note.
    """
    needed = {}
    empty_default = False
    for element in [clone] + clone.descendant_elements():
        names = [(element.qualified_name, True)] + [
            (attribute, False) for attribute in element.attributes
        ]
        for name, is_element_name in names:
            namespace = name.namespace
            prefix = namespace.prefix if namespace is not None else None
            if prefix == "xml":
                continue
            if namespace is None:
                # Default namespaces apply to element names, never to attributes.
                if (
                    is_element_name
                    and prefix is None
                    and element.lookup_namespace(None) is not None
                ):
                    empty_default = True
                continue
            current = element.lookup_namespace(prefix)
            if current is None or current.uri != namespace.uri:
                needed[prefix] = namespace

    if empty_default and clone.lookup_namespace(None) is not None:
        clone.undeclare_default_namespace()
    for prefix, namespace in needed.items():
        current = clone.lookup_namespace(prefix)
        if current is None or current.uri != namespace.uri:
            clone.declare_namespace(namespace)


def _copy_metadata(source, target, *, name=True, identifier=False):
    """Copy SBase metadata, but not structural identifiers or network data."""
    for attribute in _METADATA_ATTRIBUTES:
        _copy_attribute(source, target, attribute)
    if name:
        _copy_attribute(source, target, "name")
    if identifier:
        _copy_attribute(source, target, "id")

    # notes and annotation must precede the other children of an SBML object.
    for child in list(target.child_elements()):
        if child.local_name in ("notes", "annotation"):
            child.detach()
    clones = []
    for child_name in ("notes", "annotation"):
        source_children = _children(source, child_name)
        if source_children:
            clone = source_children[0].deep_clone_into(target.document)
            clones.append(clone)
    for index, clone in enumerate(clones):
        target.insert_child(index, clone)
        _copy_namespaces(clone)


def _normalized_species_names(species):
    """Return the names assigned by AEON's SBML reader to source species.

    AEON replaces every character outside ``[a-zA-Z0-9_]`` and resolves
    duplicate normalized names by prefixing the source ID.  Reproducing that
    small mapping lets us associate source XML objects with the renamed objects
    in the exported document without changing any network content.
    """
    identifiers = [_attribute(item, "id", QUAL_NAMESPACE) for item in species]
    if any(identifier is None for identifier in identifiers):
        raise ValueError("Every qualitative species must have an ID")
    if len(set(identifiers)) != len(identifiers):
        raise ValueError("Qualitative species IDs must be unique")

    id_to_name = {}
    name_to_id = {}
    duplicates = set()
    for item, identifier in zip(species, identifiers):
        name = _attribute(item, "name", QUAL_NAMESPACE)
        if name is None:
            name = identifier
        normalized = re.sub(r"[^a-zA-Z0-9_]", "_", name)
        if normalized in name_to_id:
            duplicates.add(name_to_id[normalized])
            duplicates.add(identifier)
        # Keep the last ID, as the Rust implementation does.
        name_to_id[normalized] = identifier
        id_to_name[identifier] = normalized

    for identifier in duplicates:
        current = id_to_name[identifier]
        base = f"{identifier}_{current}"
        updated = base
        index = 0
        while updated in name_to_id:
            updated = f"{base}_{index}"
            index += 1
        id_to_name[identifier] = updated
    return id_to_name


def _output_species(transition):
    outputs = _items(transition, "listOfOutputs", "output")
    if not outputs:
        return None
    return _attribute(outputs[0], "qualitativeSpecies", QUAL_NAMESPACE)


def _input_species(input_element):
    return _attribute(input_element, "qualitativeSpecies", QUAL_NAMESPACE)


def _term_key(term):
    return term.local_name, _attribute(term, "resultLevel", QUAL_NAMESPACE)


def _insert_before_network_lists(model, element):
    for child in model.element.child_elements():
        if child.local_name in _NETWORK_LISTS:
            model.element.insert_before(child, element)
            return
    model.element.append_child(element)


def _rewrite_layout_references(layout_list, species_map):
    for element in [layout_list] + layout_list.descendant_elements():
        if element.local_name != "generalGlyph":
            continue
        reference = _attribute(element, "reference", LAYOUT_NAMESPACE)
        target = species_map.get(reference)
        if target is not None:
            _set_attribute(element, "reference", target, LAYOUT_NAMESPACE)


def _copy_containers(source_model, target_model, species_map):
    """Copy compartments and layouts omitted by the AEON SBML exporter."""
    target_document = target_model.sbml_root
    for source_list in source_model.element.child_elements():
        if source_list.local_name not in ("listOfCompartments", "listOfLayouts"):
            continue
        if _children(target_model.element, source_list.local_name):
            # AEON currently emits neither container.  If a caller supplies a
            # target that already has one, retain its structure and merge only
            # metadata for compartments with matching IDs.
            if source_list.local_name == "listOfCompartments":
                target_items = _items(
                    target_model.element, "listOfCompartments", "compartment"
                )
                target_by_id = {
                    _attribute(item, "id"): item for item in target_items
                }
                for source_item in _items(
                    source_model.element, "listOfCompartments", "compartment"
                ):
                    target_item = target_by_id.get(_attribute(source_item, "id"))
                    if target_item is not None:
                        _copy_metadata(source_item, target_item)
            continue

        clone = source_list.deep_clone_into(target_document.xml_document)
        if source_list.local_name == "listOfLayouts":
            _rewrite_layout_references(clone, species_map)
        _insert_before_network_lists(target_model, clone)
        _copy_namespaces(clone)


def migrate_metadata(
    source_sbml: str,
    target_sbml: str,
    variable_map: Mapping[str, str] | None = None,
) -> str:
    """Return ``target_sbml`` enriched with metadata from ``source_sbml``.

    ``variable_map`` optionally maps source qualitative-species IDs to target
    species IDs.  By default the mapping is derived using AEON's SBML name
    normalization followed by the workflow's ``v_`` prefix.  Metadata attached
    to objects that no longer exist in the target is not invented or moved to a
    different object.
    """
    source_document = sbml.reads(source_sbml)
    target_document = sbml.reads(target_sbml)
    source_model = source_document.model
    target_model = target_document.model
    if source_model is None or target_model is None:
        raise ValueError("Both SBML documents must contain a model")

    _copy_metadata(source_document.root, target_document.root, identifier=True)
    _copy_metadata(source_model.element, target_model.element, identifier=True)

    source_species = _items(
        source_model.element, "listOfQualitativeSpecies", "qualitativeSpecies"
    )
    target_species = _items(
        target_model.element, "listOfQualitativeSpecies", "qualitativeSpecies"
    )
    if variable_map is None:
        normalized = _normalized_species_names(source_species)
        variable_map = {
            identifier: "v_" + name for identifier, name in normalized.items()
        }
    else:
        variable_map = dict(variable_map)

    target_species_by_id = {
        _attribute(item, "id", QUAL_NAMESPACE): item for item in target_species
    }
    species_map = {}
    for source_item in source_species:
        source_id = _attribute(source_item, "id", QUAL_NAMESPACE)
        target_id = variable_map.get(source_id)
        target_item = target_species_by_id.get(target_id)
        if target_item is None:
            continue
        species_map[source_id] = target_id
        # The target name is the normalized AEON variable name.  Copying the
        # source name here would change how AEON reads the exported network.
        _copy_metadata(source_item, target_item, name=False)

    source_transitions = _items(
        source_model.element, "listOfTransitions", "transition"
    )
    target_transitions = _items(
        target_model.element, "listOfTransitions", "transition"
    )
    target_by_output = {}
    for target_transition in target_transitions:
        output = _output_species(target_transition)
        if output is not None:
            target_by_output.setdefault(output, []).append(target_transition)

    for source_transition in source_transitions:
        source_output = _output_species(source_transition)
        target_output = species_map.get(source_output)
        candidates = target_by_output.get(target_output, [])
        if len(candidates) != 1:
            continue
        target_transition = candidates[0]
        _copy_metadata(source_transition, target_transition)

        target_inputs = _items(target_transition, "listOfInputs", "input")
        target_inputs_by_species = {}
        for target_input in target_inputs:
            target_inputs_by_species.setdefault(
                _input_species(target_input), []
            ).append(target_input)
        copied_inputs = set()
        for source_input in _items(source_transition, "listOfInputs", "input"):
            target_species_id = species_map.get(_input_species(source_input))
            candidates = target_inputs_by_species.get(target_species_id, [])
            if len(candidates) == 1 and id(candidates[0]) not in copied_inputs:
                _copy_metadata(source_input, candidates[0])
                copied_inputs.add(id(candidates[0]))

        target_outputs = _items(target_transition, "listOfOutputs", "output")
        source_outputs = _items(source_transition, "listOfOutputs", "output")
        if len(target_outputs) == 1 and len(source_outputs) == 1:
            _copy_metadata(source_outputs[0], target_outputs[0])

        source_terms = {}
        for list_element in _children(source_transition, "listOfFunctionTerms"):
            for term in list_element.child_elements():
                if term.local_name in ("defaultTerm", "functionTerm"):
                    source_terms[_term_key(term)] = term
        for list_element in _children(target_transition, "listOfFunctionTerms"):
            for term in list_element.child_elements():
                if term.local_name in ("defaultTerm", "functionTerm"):
                    source_term = source_terms.get(_term_key(term))
                    if source_term is not None:
                        _copy_metadata(source_term, term)

    _copy_containers(source_model, target_model, species_map)
    return target_document.to_string()
