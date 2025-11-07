export default function PayFeeModal({ fee, onClose }) {
  return (
    <div className="fixed inset-0 bg-black bg-opacity-70 flex items-center justify-center">
      <div className="bg-white text-black p-6 rounded-xl shadow-xl w-80">
        <h2 className="text-lg font-bold mb-4">Pay Seller Fee</h2>
        <p className="mb-4">You need to pay PKR {fee.toFixed(2)} before confirming the order.</p>
        <button
          className="bg-green-500 text-white px-4 py-2 rounded mr-2"
          onClick={onClose}
        >
          Pay Now (Demo)
        </button>
      </div>
    </div>
  );
}
