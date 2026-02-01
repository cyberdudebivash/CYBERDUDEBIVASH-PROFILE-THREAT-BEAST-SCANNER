export default function Pricing() {
  const subscribe = async (plan) => {
    const email = prompt("Enter your email for billing");
    const res = await fetch("/api/billing/checkout?plan=" + plan + "&email=" + email, {
      method: "POST"
    });
    const data = await res.json();
    window.location.href = data.checkout_url;
  };

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
      <Plan name="Free" price="$0" />
      <Plan name="Pro" price="$19/mo" onClick={() => subscribe("pro")} />
      <Plan name="Enterprise" price="$499/mo" onClick={() => subscribe("enterprise")} />
    </div>
  );
}

function Plan({ name, price, onClick }) {
  return (
    <div className="border p-6 rounded-xl bg-gray-900">
      <h3 className="text-xl text-cyan-400">{name}</h3>
      <p className="text-3xl my-4">{price}</p>
      {onClick && (
        <button onClick={onClick} className="bg-cyan-500 px-4 py-2 rounded">
          Subscribe
        </button>
      )}
    </div>
  );
}
