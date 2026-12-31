from pysyslink_toolkit.block_libraries.BlockComposition import BlockComposition
from pysyslink_toolkit.block_libraries.BlockLibraryPlugin import BlockLibraryPlugin


class FirstOrderPlugin(BlockLibraryPlugin):
    def _compile_block(self, high_level_block, pslk_path):
        values = {name: entry["value"] for name, entry in high_level_block.properties.items()}
        gain, time_constant = values["Gain"], values["TimeConstant"]

        # derivative = (gain * input - output) / time_constant
        composition = BlockComposition(high_level_block)
        derivative = composition.add(
            "derivative", "BasicBlocks/Adder", [composition.inputs[0], "double"],
            {"Gains": ("double[]", [gain / time_constant, -1 / time_constant])},
        )
        output = composition.add(
            "state", "BasicBlocks/Integrator", [derivative],
            {"InitialValue": ("double", values["InitialValue"]),
             "ContinuousSampleTimeGroup": ("int", values["ContinuousSampleTimeGroup"])},
        )
        composition.connect(output, derivative, 1)
        composition.set_output(0, output)
        return composition.build()
