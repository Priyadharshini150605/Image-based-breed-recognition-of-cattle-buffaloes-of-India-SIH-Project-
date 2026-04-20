import React, { useState, useRef } from 'react';
import { Upload, X, Loader2 } from 'lucide-react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

const ImageUpload = () => {
    const [dragActive, setDragActive] = useState(false);
    const [file, setFile] = useState(null);
    const [preview, setPreview] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    const inputRef = useRef(null);
    const navigate = useNavigate();

    const handleDrag = (e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setDragActive(true);
        } else if (e.type === "dragleave") {
            setDragActive(false);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            handleFile(e.dataTransfer.files[0]);
        }
    };

    const handleChange = (e) => {
        e.preventDefault();
        if (e.target.files && e.target.files[0]) {
            handleFile(e.target.files[0]);
        }
    };

    const handleFile = (file) => {
        setFile(file);
        setError(null); // Clear error on new file
        const reader = new FileReader();
        reader.onloadend = () => {
            setPreview(reader.result);
        };
        reader.readAsDataURL(file);
    };

    const clearFile = () => {
        setFile(null);
        setPreview(null);
        setError(null);
    };

    const handleUpload = async () => {
        if (!file) return;
        setLoading(true);
        const formData = new FormData();
        formData.append('file', file);

        try {
            // Assuming backend is running on port 5000
            const response = await axios.post('http://127.0.0.1:5000/api/predict', formData, {
                headers: { 'Content-Type': 'multipart/form-data' }
            });

            if (response.data.invalid) {
                setError(response.data.error);
                setLoading(false);
                return;
            }

            navigate('/result', { state: { result: response.data } });
        } catch (error) {
            console.error("Upload failed", error);
            alert("Prediction failed. Please ensure backend is running.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="w-full max-w-xl mx-auto">
            <div
                className={`relative border-2 border-dashed rounded-3xl p-8 transition-all duration-300 ${dragActive ? 'border-nature-500 bg-nature-50' : 'border-gray-200 hover:border-nature-300'
                    }`}
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
            >
                <input
                    ref={inputRef}
                    type="file"
                    className="hidden"
                    onChange={handleChange}
                    accept="image/*"
                />

                {!preview ? (
                    <div className="text-center space-y-4">
                        <div className="bg-nature-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                            <Upload className="w-8 h-8 text-nature-600" />
                        </div>
                        <h3 className="text-xl font-semibold text-gray-900">Upload Cattle Image</h3>
                        <p className="text-gray-500">Drag & drop or click to browse</p>
                        <button
                            onClick={() => inputRef.current.click()}
                            className="btn-primary mt-4"
                        >
                            Select Image
                        </button>
                    </div>
                ) : (
                    <div className="relative">
                        <img src={preview} alt="Preview" className="w-full h-64 object-cover rounded-2xl shadow-sm" />
                        <button
                            onClick={clearFile}
                            className="absolute top-2 right-2 bg-white/90 p-2 rounded-full shadow-lg hover:bg-red-50 text-gray-600 hover:text-red-500"
                        >
                            <X className="w-5 h-5" />
                        </button>

                        <div className="mt-6 flex justify-center">
                            <button
                                onClick={handleUpload}
                                disabled={loading}
                                className={`btn-primary w-full py-3 text-lg flex items-center justify-center space-x-2 ${loading ? 'opacity-70 cursor-not-allowed' : ''}`}
                            >
                                {loading ? (
                                    <>
                                        <Loader2 className="w-5 h-5 animate-spin" />
                                        <span>Analyzing...</span>
                                    </>
                                ) : (
                                    <span>Identify Breed</span>
                                )}
                            </button>
                        </div>
                    </div>
                )}
            </div>

            {error && (
                <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-2xl flex items-start space-x-3 text-red-700 animate-shake">
                    <div className="bg-red-100 p-1.5 rounded-full mt-0.5">
                        <X className="w-4 h-4 text-red-600" />
                    </div>
                    <div>
                        <p className="font-semibold">Prediction Halted</p>
                        <p className="text-sm opacity-90">{error}</p>
                    </div>
                </div>
            )}
        </div>
    );
};

export default ImageUpload;
