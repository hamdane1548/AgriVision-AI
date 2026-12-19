import AnimatedImages from "@/components/ui/button";
import AnimatedSection from "@/components/ui/button";
import Navbar from "@/components/ui/Navbar";
import { RollingText } from "@animate-ui/react/primitives/texts/rolling";
import { ShimmeringText } from "@animate-ui/react/primitives/texts/shimmering";
import {
  TypingText,
  TypingTextCursor,
} from "@animate-ui/react/primitives/texts/typing";
import { Feather } from "lucide-react";

const HomePages = () => {
  return (
    <div>
      <Navbar />
      <main className="relative flex h-[800px] w-full">
        <div className="w-full h-full ">
          <div className="w-full h-60 flex flex-col items-center">
            <div className="px-4 flex justify-between items-center space-x-4 text-[12px] py-1 text-gray-500 border-[0.1px] border-gray-800/40  bg-gray-300/50 ">
              <ShimmeringText text="AI Crop Disease Detection & Smart Monitoring" />
              <div className="w-7  h-7 bg-black flex items-center justify-center">
                <Feather size={13} color="white"></Feather>
              </div>
            </div>
            <h1 className="text-gray-400 mt-5 text-3xl font-semibold">
              The Future of Farming Starts Here
            </h1>
            <TypingText
              className="text-black text-3xl font-semibold mt-3"
              text={[
                "From Field Data to Smarter Decisions.",
                "See More. Grow Smarter",
                "Your Crops. Your Data. Your Intelligence.",
              ]}
              loop
            >
              <TypingTextCursor />
            </TypingText>
            <p className="text-[12px] w-100 mt-4 text-center">
              Monitor crops, detect diseases early, and transform agricultural
              data into actionable insights with AI-powered precision farming.
            </p>
            <div className="w-100 h-14  mt-2 flex items-center justify-center">
              <button className="border px-4 border-gray-500/50 text-[14px] py-1">
                Get Started
              </button>
            </div>
          </div>
        </div>
        <div className="w-full h-auto absolute bottom-10 ">
          <div className="w-full h-auto flex items-center justify-center">
            <div className="w-200 h-50 isolate aspect-video w-96 rounded-xl bg-white/20 shadow-lg ring-1 ring-black/5   z-10 "></div>
          </div>
        </div>
        <AnimatedImages image={"/images/image.png"}></AnimatedImages>
      </main>
    </div>
  );
};

export default HomePages;
