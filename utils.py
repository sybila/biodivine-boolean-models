from pathlib import Path
from biodivine_aeon import *
import copy
import re

# Note that the methods assume that the model is in the "canonical" format,
# i.e. with all inputs as free.

def inputs_free(model):
	return copy.copy(model)

def inputs_constant(model: BooleanNetwork, constant: bool):
	model = copy.copy(model)
	for var in model.variables():
		if len(model.predecessors(var)) == 0:
			model.set_update_function(var, UpdateFunction.mk_const(model, constant))
	return model

def inputs_identity(model: BooleanNetwork):
	# For identity, we have to also add self-regulations to inputs.
	new_model = copy.copy(model)
	for variable in new_model.variables():
		if len(new_model.predecessors(variable)) == 0:
			reg: IdRegulation = { 'source': variable,
				'target': variable,
				'essential': True,
				'sign': '+'
			}
			new_model.ensure_regulation(reg)
			new_model.set_update_function(variable, UpdateFunction.mk_var(new_model, variable))

	return new_model

AEON_V2_COMMENT = "# New experimental AEON format (v2), with support for dual regulation signs.\n"


def to_aeon_v2(model: BooleanNetwork):
	"""Export the experimental AEON format, including dual regulation signs."""
	return AEON_V2_COMMENT + model.to_aeon()


def to_aeon_legacy(model: BooleanNetwork):
	"""Export the established AEON format without changing regulation order."""
	lines = model.to_aeon().splitlines(keepends=True)
	for index, line in enumerate(lines):
		if line.startswith('$'):
			break
		# Dual essential and non-essential regulations become unrestricted
		# essential and non-essential regulations, respectively.
		lines[index] = re.sub(
			r' -\*(\?)? ',
			lambda match: ' -?' + (match.group(1) or '') + ' ',
			line,
		)
	return ''.join(lines)


def relax_dual_regulations(model: BooleanNetwork):
	"""Return a copy in which dual regulations have unrestricted monotonicity."""
	model = copy.copy(model)
	for regulation in model.regulations():
		if regulation['sign'] == '*':
			regulation['sign'] = None
			model.ensure_regulation(regulation)
	return model


def output_model(dir: str, model: BooleanNetwork, id: int, format: str, suffix: str = "", infer_graph: bool = False):
	if infer_graph:
		model = model.infer_valid_graph()

	# Before printing, normalize variable names.
	normalize_names(model)

	if format == "aeon-v2":
		Path(f"{dir}/{id:03d}{suffix}.v2.aeon").write_text(to_aeon_v2(model))
	elif format == "aeon":
		if infer_graph:
			# Inferred variants use the new format directly, as in the model directory.
			Path(f"{dir}/{id:03d}{suffix}.aeon").write_text(to_aeon_v2(model))
		else:
			# Textual relaxation preserves the order of regulations in the legacy output.
			Path(f"{dir}/{id:03d}{suffix}.aeon").write_text(to_aeon_legacy(model))
	else:
		# Keep the established non-AEON formats unchanged as well.
		model = relax_dual_regulations(model)

	if format == "bnet":
		Path(f"{dir}/{id:03d}{suffix}.bnet").write_text(model.to_bnet())
	if format == "sbml":
		Path(f"{dir}/{id:03d}{suffix}.sbml").write_text(model.to_sbml())
	if format == "bma":
		Path(f"{dir}/{id:03d}{suffix}.bma.json").write_text(model.to_bma_json(pretty=True))
	if format == "booleannet":
		Path(f"{dir}/{id:03d}{suffix}.booleannet.txt").write_text(model.to_booleannet())

def normalize_names(model: BooleanNetwork):
	for name in model.variable_names():
		if '-' in name or '/' in name or ',' in name or "." in name or ' ' in name:
			model.set_variable_name(name, name.replace('-', '_').replace('/', '_').replace(',', '_').replace('.', '_').replace(' ', '_'))

def input_list(model: BooleanNetwork) -> list[str]:
	result = []
	for name in model.variable_names():
		if len(model.predecessors(name)) == 0:
			result.append(name)
	return result

def output_list(model: BooleanNetwork) -> list[str]:
	result = []
	for name in model.variable_names():
		if len(model.successors(name)) == 0:
			result.append(name)
	return result

def variable_list(model: BooleanNetwork) -> list[str]:
	result = []
	for name in model.variable_names():
		if len(model.successors(name)) > 0 and len(model.predecessors(name)) > 0:
			result.append(name)
	return result