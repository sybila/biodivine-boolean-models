import unittest

from biodivine import sbml
from biodivine_aeon import BooleanNetwork

from sbml_metadata import (
    LAYOUT_NAMESPACE,
    _attribute,
    _items,
    _normalized_species_names,
    migrate_metadata,
)


CORE = "http://www.sbml.org/sbml/level3/version1/core"
QUAL = "http://www.sbml.org/sbml/level3/version1/qual/version1"
XHTML = "http://www.w3.org/1999/xhtml"
RDF = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
MATHML = "http://www.w3.org/1998/Math/MathML"


def _document(body, extra_namespaces=""):
    return (
        f'<sbml xmlns="{CORE}" xmlns:qual="{QUAL}" qual:required="true" '
        f'{extra_namespaces}>{body}</sbml>'
    )


def _source_document():
    # The RDF and layout prefixes are declared on the root deliberately: a
    # metadata subtree must not depend on declarations being copied with it.
    return _document(
        """
        <model id="source_model" name="Source model" metaid="model-meta">
          <notes><body xmlns="http://www.w3.org/1999/xhtml"><p>model notes</p></body></notes>
          <annotation><rdf:RDF><rdf:Description rdf:about="#model-meta"/></rdf:RDF></annotation>
          <qual:listOfQualitativeSpecies>
            <qual:qualitativeSpecies qual:id="S_1" qual:name="A-B" qual:maxLevel="1" qual:constant="false" metaid="species-meta">
              <notes><body xmlns="http://www.w3.org/1999/xhtml"><p>species notes</p></body></notes>
              <annotation><rdf:RDF><rdf:Description rdf:about="#species-meta"/></rdf:RDF></annotation>
            </qual:qualitativeSpecies>
          </qual:listOfQualitativeSpecies>
          <qual:listOfTransitions>
            <qual:transition qual:id="tr_S_1" qual:name="transition name" metaid="transition-meta">
              <notes><body xmlns="http://www.w3.org/1999/xhtml"><p>transition notes</p></body></notes>
              <qual:listOfInputs>
                <qual:input qual:id="input" qual:qualitativeSpecies="S_1" qual:sign="positive" qual:transitionEffect="none" metaid="input-meta">
                  <notes><body xmlns="http://www.w3.org/1999/xhtml"><p>input notes</p></body></notes>
                </qual:input>
              </qual:listOfInputs>
              <qual:listOfOutputs>
                <qual:output qual:qualitativeSpecies="S_1" qual:transitionEffect="assignmentLevel" metaid="output-meta"/>
              </qual:listOfOutputs>
              <qual:listOfFunctionTerms>
                <qual:functionTerm qual:resultLevel="1" metaid="function-meta"><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><eq/><ci>S_1</ci><cn type="integer">1</cn></apply></math></qual:functionTerm>
                <qual:defaultTerm qual:resultLevel="0" metaid="default-meta"/>
              </qual:listOfFunctionTerms>
            </qual:transition>
          </qual:listOfTransitions>
          <listOfCompartments><compartment id="comp" name="compartment name" metaid="compartment-meta"/></listOfCompartments>
          <layout:listOfLayouts>
            <layout:layout id="layout" layout:name="layout name">
              <layout:dimensions layout:height="100" layout:width="200"/>
              <layout:listOfAdditionalGraphicalObjects>
                <layout:generalGlyph layout:id="glyph" layout:reference="S_1"><layout:boundingBox><layout:position layout:x="1" layout:y="2"/></layout:boundingBox></layout:generalGlyph>
              </layout:listOfAdditionalGraphicalObjects>
            </layout:layout>
          </layout:listOfLayouts>
        </model>
        """,
        'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" '
        'xmlns:layout="http://www.sbml.org/sbml/level3/version1/layout/version1"',
    )


def _target_document():
    return _document(
        """
        <model>
          <qual:listOfQualitativeSpecies>
            <qual:qualitativeSpecies qual:id="v_A_B" qual:name="v_A_B" qual:maxLevel="1" qual:constant="false"/>
          </qual:listOfQualitativeSpecies>
          <qual:listOfTransitions>
            <qual:transition qual:id="tr_v_A_B">
              <qual:listOfInputs><qual:input qual:id="target-input" qual:qualitativeSpecies="v_A_B" qual:sign="positive" qual:transitionEffect="none"/></qual:listOfInputs>
              <qual:listOfOutputs><qual:output qual:qualitativeSpecies="v_A_B" qual:transitionEffect="assignmentLevel"/></qual:listOfOutputs>
              <qual:listOfFunctionTerms>
                <qual:functionTerm qual:resultLevel="1"><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><eq/><ci>v_A_B</ci><cn type="integer">1</cn></apply></math></qual:functionTerm>
                <qual:defaultTerm qual:resultLevel="0"/>
              </qual:listOfFunctionTerms>
            </qual:transition>
          </qual:listOfTransitions>
        </model>
        """
    )


class SbmlMetadataTest(unittest.TestCase):
    def test_metadata_and_layout_are_migrated_without_changing_network(self):
        target = _target_document()
        result = migrate_metadata(_source_document(), target)
        document = sbml.reads(result)
        model = document.model

        self.assertEqual(model.id, "source_model")
        self.assertEqual(model.name, "Source model")
        self.assertEqual(model.meta_id, "model-meta")
        self.assertIsNotNone(model.notes)
        self.assertIsNotNone(model.annotation)

        species = list(model.qual_species)[0]
        # Structural names remain those of the transformed AEON model.
        self.assertEqual(species.id, "v_A_B")
        self.assertEqual(species.name, "v_A_B")
        self.assertEqual(species.meta_id, "species-meta")
        self.assertIsNotNone(species.notes)
        self.assertIsNotNone(species.annotation)

        transition = list(model.transitions)[0]
        self.assertEqual(transition.meta_id, "transition-meta")
        self.assertEqual(transition.qual_name, "transition name")
        self.assertIsNotNone(transition.notes)
        input_element = list(transition.inputs)[0]
        self.assertEqual(input_element.meta_id, "input-meta")
        self.assertIsNotNone(input_element.notes)
        output_element = list(transition.outputs)[0]
        self.assertEqual(output_element.meta_id, "output-meta")
        terms = list(transition.function_terms)
        self.assertEqual({term.meta_id for term in terms}, {"function-meta", "default-meta"})

        self.assertEqual(len(list(model.compartments)), 1)
        self.assertEqual(list(model.compartments)[0].meta_id, "compartment-meta")
        layouts = list(model.layouts)
        self.assertEqual(len(layouts), 1)
        glyph = next(
            element
            for element in layouts[0].element.descendant_elements()
            if element.local_name == "generalGlyph"
        )
        self.assertEqual(_attribute(glyph, "reference", LAYOUT_NAMESPACE), "v_A_B")

        self.assertEqual(
            BooleanNetwork.from_sbml(result).to_aeon(),
            BooleanNetwork.from_sbml(target).to_aeon(),
        )

    def test_duplicate_normalized_names_use_source_ids(self):
        document = sbml.reads(
            _document(
                """
                <model><qual:listOfQualitativeSpecies>
                  <qual:qualitativeSpecies qual:id="S_1" qual:name="A-B"/>
                  <qual:qualitativeSpecies qual:id="S_2" qual:name="A B"/>
                </qual:listOfQualitativeSpecies></model>
                """
            )
        )
        species = _items(document.model.element, "listOfQualitativeSpecies", "qualitativeSpecies")
        self.assertEqual(
            _normalized_species_names(species),
            {"S_1": "S_1_A_B", "S_2": "S_2_A_B"},
        )


if __name__ == "__main__":
    unittest.main()
