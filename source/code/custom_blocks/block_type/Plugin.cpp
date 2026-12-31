#include <PySysLinkBase/IBlockFactory.h>
#include <PySysLinkBase/ISimulationBlock.h>
#include <PySysLinkBase/Logging.h>
#include <PySysLinkBase/PortsAndSignalValues/SignalValue.h>

using namespace PySysLinkBase;

// All the libraries are loaded together, so the names of their classes can not be repeated
namespace MyLanguage
{
    // This block multiplies its input by a gain. A real one would call the other language or program
    class MyBlock : public ISimulationBlock
    {
        private:
            std::vector<std::shared_ptr<InputPort>> inputPorts;
            std::vector<std::shared_ptr<OutputPort>> outputPorts;
            std::shared_ptr<SampleTime> sampleTime;
            double gain;

        public:
            MyBlock(std::map<std::string, ConfigurationValue> configuration, std::shared_ptr<IBlockEventsHandler> eventsHandler)
                : ISimulationBlock(configuration, eventsHandler),
                  gain(ConfigurationValueManager::TryGetConfigurationValue<double>("Gain", configuration))
            {
                // The first argument of the input is the direct feedthrough
                inputPorts.push_back(std::make_shared<InputPort>(true, std::make_shared<SignalValue<double>>(0.0)));
                outputPorts.push_back(std::make_shared<OutputPort>(std::make_shared<SignalValue<double>>(0.0)));
                sampleTime = std::make_shared<SampleTime>(SampleTimeType::inherited,
                    std::vector<SampleTimeType>{SampleTimeType::constant, SampleTimeType::continuous, SampleTimeType::discrete});
                PSL_LOG_DEBUG("plugin/my-language", "Created {}", GetDescription());
            }

            const std::shared_ptr<SampleTime> GetSampleTime() const override { return sampleTime; }
            void SetSampleTime(std::shared_ptr<SampleTime> newSampleTime) override { sampleTime = newSampleTime; }

            std::vector<std::shared_ptr<InputPort>> GetInputPorts() const override { return inputPorts; }
            const std::vector<std::shared_ptr<OutputPort>> GetOutputPorts() const override { return outputPorts; }

            const std::vector<std::shared_ptr<OutputPort>> _ComputeOutputsOfBlock(const std::shared_ptr<SampleTime>, double, bool) override
            {
                double input = dynamic_cast<const SignalValue<double>&>(inputPorts[0]->GetValueReference()).GetPayload();
                outputPorts[0]->SetValue(std::make_shared<SignalValue<double>>(gain * input));
                return outputPorts;
            }

            bool _TryUpdateConfigurationValue(std::string, ConfigurationValue) override { return false; }
    };

    class MyBlockFactory : public IBlockFactory
    {
        public:
            std::shared_ptr<ISimulationBlock> CreateBlock(
                std::map<std::string, ConfigurationValue> configuration, std::shared_ptr<IBlockEventsHandler> eventsHandler) override
            {
                return std::make_shared<MyBlock>(configuration, eventsHandler);
            }
    };
}

// The engine looks for this function. The name in the registry is the blockType of the blocks
extern "C" void RegisterBlockFactories(
    std::map<std::string, std::shared_ptr<IBlockFactory>>& registry, std::map<std::string, ConfigurationValue> pluginConfiguration)
{
    registry["MyLanguage"] = std::make_shared<MyLanguage::MyBlockFactory>();
}

PSL_DEFINE_PLUGIN_LOGGER("plugin/my-language");
