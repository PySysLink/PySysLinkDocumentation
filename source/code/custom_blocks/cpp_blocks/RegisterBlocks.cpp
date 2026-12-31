#include <stdexcept>
#include <BlockTypeSupports/BasicCppSupport/IBasicCppBlockFactory.h>
#include "PeakHold.h"

namespace MyCppBlocks
{
    class MyBlockFactory : public BlockTypeSupports::BasicCppSupport::IBasicCppBlockFactory
    {
        public:
            std::vector<std::string> GetSupportedBlockClasses() const override
            {
                return {"MyCppBlocks/PeakHold"};
            }

            std::unique_ptr<PySysLinkBase::ISimulationBlock> CreateBlock(
                std::string blockClass, std::map<std::string, ConfigurationValue> configuration,
                std::shared_ptr<PySysLinkBase::IBlockEventsHandler> eventsHandler,
                std::string inputType, std::string outputType, int, int) override
            {
                if (inputType != "double" || outputType != "double")
                {
                    throw std::invalid_argument(blockClass + " only supports signals of type double");
                }
                return std::make_unique<PeakHold>(configuration, eventsHandler);
            }
    };
}

// The engine looks for this function
extern "C" void RegisterBasicCppFactories(
    std::map<std::string, std::unique_ptr<BlockTypeSupports::BasicCppSupport::IBasicCppBlockFactory>>& registry)
{
    registry["MyCppBlocks"] = std::make_unique<MyCppBlocks::MyBlockFactory>();
}
