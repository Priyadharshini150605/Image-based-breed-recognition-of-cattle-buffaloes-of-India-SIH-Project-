import React from 'react';
import { useLocation, Link } from 'react-router-dom';
import Navbar from '../components/Navbar';
import { ArrowLeft, CheckCircle, Info, Droplet, Thermometer } from 'lucide-react';

const Result = () => {
    const location = useLocation();
    const result = location.state?.result;

    if (!result) {
        return (
            <div className="min-h-screen bg-earth-50 flex items-center justify-center">
                <div className="text-center">
                    <h2 className="text-2xl font-bold text-gray-900">No result found</h2>
                    <Link to="/" className="text-nature-600 hover:underline mt-4 block">Go back home</Link>
                </div>
            </div>
        );
    }

    const { breed, confidence, info, image_url } = result;

    return (
        <div className="min-h-screen bg-earth-50">
            <Navbar />
            <div className="pt-24 px-4 sm:px-6 lg:px-8 pb-20">
                <div className="max-w-4xl mx-auto">
                    <Link to="/" className="inline-flex items-center text-gray-600 hover:text-nature-600 mb-8 font-medium">
                        <ArrowLeft className="w-4 h-4 mr-2" />
                        Back to Upload
                    </Link>

                    <div className="glass-panel rounded-3xl overflow-hidden shadow-2xl">
                        <div className="md:flex">
                            {/* Image Section */}
                            <div className="md:w-1/2 p-6">
                                <div className="relative group">
                                    <img
                                        src={`http://127.0.0.1:5000${image_url}`}
                                        alt={breed}
                                        className="w-full h-[400px] object-cover rounded-2xl shadow-lg border-4 border-white"
                                    />
                                    <div className="absolute top-4 right-4 bg-nature-600 text-white px-4 py-2 rounded-full font-bold shadow-lg">
                                        {(confidence * 100).toFixed(1)}% Match
                                    </div>
                                </div>
                            </div>

                            {/* Details Section */}
                            <div className="md:w-1/2 p-8 bg-white/50">
                                <h1 className="text-5xl font-extrabold text-nature-900 mb-2">{breed}</h1>
                                <p className="text-xl text-nature-600 font-medium mb-6 italic">
                                    {info.origin || "Origin information unavailable"}
                                </p>

                                <div className="grid grid-cols-1 gap-6 mb-8">
                                    <InfoItem icon={<Droplet className="w-6 h-6" />} label="Milk Yield" value={info.milk_yield} />
                                    <InfoItem icon={<Thermometer className="w-6 h-6" />} label="Adaptability" value={info.adaptability} />
                                    <InfoItem icon={<CheckCircle className="w-6 h-6" />} label="Physical Traits" value={info.traits?.Appearance} />
                                </div>

                                {/* Health/Care Tips Section */}
                                <div className="bg-nature-100/50 p-4 rounded-2xl border border-nature-200 mb-8">
                                    <div className="flex items-center space-x-2 mb-2">
                                        <Info className="w-5 h-5 text-nature-700" />
                                        <h4 className="font-bold text-nature-900">Health & Care Tips</h4>
                                    </div>
                                    <p className="text-sm text-nature-800 leading-relaxed">
                                        {info.care_tips || "Standard bovine healthcare and regular veterinarian checkups recommended."}
                                    </p>
                                </div>

                                <div className="flex space-x-4">
                                    <button className="btn-primary flex-1 py-4 text-lg">
                                        Save Record
                                    </button>
                                </div>
                            </div>
                        </div>

                        {/* Economic Estimator Section */}
                        <div className="bg-gradient-to-r from-nature-900 to-nature-800 p-10 text-white">
                            <div className="flex flex-col md:flex-row md:items-center justify-between gap-8">
                                <div>
                                    <h3 className="text-2xl font-bold mb-2">Economic Estimator</h3>
                                    <p className="text-nature-200">Based on breed purity, age (standard 5 yrs), and yield potential.</p>
                                </div>
                                <div className="bg-white/10 backdrop-blur-md p-6 rounded-2xl border border-white/20">
                                    <p className="text-sm text-nature-200 uppercase tracking-wider font-bold mb-1">Estimated Market Value</p>
                                    <p className="text-4xl font-black text-white">
                                        {info.economic_value ? info.economic_value : "₹ 45,000 - 75,000"}
                                    </p>
                                    <div className="mt-4 flex items-center justify-between">
                                        <span className="text-xs bg-nature-500 text-white px-2 py-1 rounded">LIVE VALUATION</span>
                                        <button className="text-sm font-bold hover:underline">Calculate Exact Price →</button>
                                    </div>
                                </div>
                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </div>
    );
};

const InfoItem = ({ icon, label, value }) => (
    <div className="flex items-center space-x-4 group p-2 rounded-xl hover:bg-white/40 transition-colors">
        <div className="p-3 bg-nature-100 text-nature-600 rounded-xl group-hover:bg-nature-600 group-hover:text-white transition-colors shadow-sm">
            {icon}
        </div>
        <div>
            <h4 className="text-xs font-black text-gray-400 uppercase tracking-widest">{label}</h4>
            <p className="text-lg font-bold text-gray-800">{value || "N/A"}</p>
        </div>
    </div>
);

export default Result;
