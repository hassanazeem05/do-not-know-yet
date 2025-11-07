import { useState } from "react";
import PayFeeModal from "./components/PayFeeModal";

export default function App() {
  const [showModal, setShowModal] = useState(false);
  const [fee, setFee] = useState(0);

  const handleFee = (price) => {
    let f = price < 1000 ? price * 0.05 : price * 0.1;
    setFee(f);
    setShowModal(true);
  };

  return (
    <div className="p-10 bg-gray-900 text-white min-h-screen">
      <h1 className="text-3xl font-bold mb-4">UsedMarket 🛒</h1>
      <div className="bg-gray-800 p-6 rounded-lg shadow-lg max-w-md">
        <p className="mb-4">Product: Old Headphones</p>
        <p className="mb-4">Price: 1200 PKR</p>
        <button
          className="bg-red-500 px-4 py-2 rounded hover:bg-red-600"
          onClick={() => handleFee(1200)}
        >
          Pay Seller Fee
        </button>
      </div>

      {showModal && <PayFeeModal fee={fee} onClose={() => setShowModal(false)} />}
    </div>
  );
}
