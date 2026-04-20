import React from 'react';
import Navbar from '../components/Navbar';
import ImageUpload from '../components/ImageUpload';
import { ArrowRight, Leaf, ShieldCheck, Zap } from 'lucide-react';

const Home = () => {
    return (
        <div className="min-h-screen bg-earth-50">
            <Navbar />

            {/* Hero Section */}
            <section className="relative pt-32 pb-20 px-4 sm:px-6 lg:px-8 overflow-hidden">
                <div className="absolute top-0 left-0 w-full h-full bg-gradient-to-b from-nature-50 to-earth-50 -z-10"></div>
                <div className="absolute top-[-10%] right-[-5%] w-96 h-96 bg-nature-200/50 rounded-full blur-3xl"></div>
                <div className="absolute bottom-[10%] left-[-10%] w-72 h-72 bg-earth-200/50 rounded-full blur-3xl"></div>

                <div className="max-w-7xl mx-auto text-center">
                    <h1 className="text-5xl md:text-7xl font-extrabold text-nature-900 tracking-tight mb-6 animate-fade-in-up">
                        Know Your <span className="text-transparent bg-clip-text bg-gradient-to-r from-nature-600 to-nature-400">Cattle</span>
                    </h1>
                    <p className="text-xl md:text-2xl text-gray-600 mb-10 max-w-3xl mx-auto leading-relaxed">
                        AI-powered breed identification for smarter dairy management.
                        Upload a photo to instantly identify Indian cattle breeds.
                    </p>

                    <div className="mb-16">
                        <ImageUpload />
                    </div>

                    {/* Features Grid */}
                    <div className="grid md:grid-cols-3 gap-8 mt-20">
                        <FeatureCard
                            icon={<Zap className="w-8 h-8 text-yellow-500" />}
                            title="Instant ID"
                            desc="Get results in seconds with 98% accuracy using advanced computer vision."
                        />
                        <FeatureCard
                            icon={<ShieldCheck className="w-8 h-8 text-blue-500" />}
                            title="Verified Data"
                            desc="Access detailed breed information verified by veterinary experts."
                        />
                        <FeatureCard
                            icon={<Leaf className="w-8 h-8 text-nature-500" />}
                            title="Farm Records"
                            desc="Maintain digital health and production records for your herd."
                        />
                    </div>
                </div>
            </section>
        </div>
    );
};

const FeatureCard = ({ icon, title, desc }) => (
    <div className="glass-panel p-8 rounded-3xl hover:-translate-y-2 transition-transform duration-300 text-left">
        <div className="mb-4 bg-white w-14 h-14 rounded-2xl flex items-center justify-center shadow-sm">
            {icon}
        </div>
        <h3 className="text-xl font-bold text-gray-900 mb-2">{title}</h3>
        <p className="text-gray-600 leading-relaxed">{desc}</p>
    </div>
);

export default Home;
