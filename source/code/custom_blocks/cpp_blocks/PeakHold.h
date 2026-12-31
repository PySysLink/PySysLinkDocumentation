#pragma once

#include <algorithm>
#include <BlockTypeSupports/BasicCppSupport/SimulationBlockCpp.h>

// All the libraries are loaded together, so the names of their classes can not be repeated
namespace MyCppBlocks
{
    using PySysLinkBase::ConfigurationValue;
    using PySysLinkBase::SampleTime;
    using PySysLinkBase::SampleTimeType;

    class PeakHold : public BlockTypeSupports::BasicCppSupport::SimulationBlockCpp<double>
    {
        private:
            double peak;

        public:
            PeakHold(std::map<std::string, ConfigurationValue> configuration, std::shared_ptr<PySysLinkBase::IBlockEventsHandler> eventsHandler)
                : SimulationBlockCpp(configuration, eventsHandler, 1, 1, true), // One input and one output, with direct feedthrough
                  peak(PySysLinkBase::ConfigurationValueManager::TryGetConfigurationValue<double>("InitialValue", configuration))
            {
                // The one of the connected blocks, that can be any of these
                this->sampleTime = std::make_shared<SampleTime>(SampleTimeType::inherited,
                    std::vector<SampleTimeType>{SampleTimeType::constant, SampleTimeType::continuous, SampleTimeType::discrete});
            }

            // It can be called several times for each instant, so it does not change the block
            std::vector<double> ComputeOutputsOfCppBlock(const std::vector<double> inputs, const std::shared_ptr<SampleTime>, double, bool) override
            {
                return {std::max(peak, inputs[0])};
            }

            // Called once for each instant, when the inputs have their final value
            void UpdateStatesOfCppBlock(const std::vector<double> inputs, const std::shared_ptr<SampleTime>, double) override
            {
                peak = std::max(peak, inputs[0]);
            }
    };
}
