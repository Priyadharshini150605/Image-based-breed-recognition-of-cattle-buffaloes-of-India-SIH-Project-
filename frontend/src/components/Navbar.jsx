import React from 'react';
import { Link } from 'react-router-dom';
import { Camera, Activity, FileText, Home } from 'lucide-react';

const Navbar = () => {
    return (
        <nav className="fixed top-0 w-full z-50 bg-white/80 backdrop-blur-md border-b border-gray-100">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="flex justify-between h-16 items-center">
                    <Link to="/" className="flex items-center space-x-2">
                        <div className="bg-nature-600 p-2 rounded-lg">
                            <Camera className="h-6 w-6 text-white" />
                        </div>
                        <span className="text-xl font-bold bg-gradient-to-r from-nature-900 to-nature-600 bg-clip-text text-transparent">
                            CattleId
                        </span>
                    </Link>

                    <div className="hidden md:flex space-x-8">
                        <NavLink to="/" icon={<Home className="w-4 h-4" />} text="Home" />
                        <NavLink to="/breeds" icon={<Activity className="w-4 h-4" />} text="Breeds" />
                        <NavLink to="/records" icon={<FileText className="w-4 h-4" />} text="Records" />
                    </div>

                    <div className="flex items-center space-x-4">
                        <button className="text-sm font-medium text-gray-500 hover:text-nature-600">
                            TAMIL
                        </button>
                        <button className="bg-nature-600 text-white px-4 py-2 rounded-full text-sm font-medium hover:bg-nature-700 transition">
                            Login
                        </button>
                    </div>
                </div>
            </div>
        </nav>
    );
};

const NavLink = ({ to, icon, text }) => (
    <Link to={to} className="flex items-center space-x-1 text-gray-600 hover:text-nature-600 transition-colors font-medium">
        {icon}
        <span>{text}</span>
    </Link>
);

export default Navbar;
