import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center mb-16">
          <h1 className="text-5xl font-bold text-gray-900 dark:text-white mb-4">
            ERP Management System
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300">
            Enterprise Resource Planning Solution
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8 max-w-6xl mx-auto">
          <ModuleCard
            title="Inventory Management"
            description="Manage products, categories, and stock movements"
            href="/inventory"
            icon="📦"
          />
          <ModuleCard
            title="Sales Management"
            description="Create and track sales orders and invoices"
            href="/sales"
            icon="💰"
          />
          <ModuleCard
            title="Purchase Management"
            description="Handle purchase orders and supplier transactions"
            href="/purchases"
            icon="🛒"
          />
          <ModuleCard
            title="Customer Management"
            description="Manage customer information and relationships"
            href="/customers"
            icon="👥"
          />
          <ModuleCard
            title="Supplier Management"
            description="Track suppliers and their details"
            href="/suppliers"
            icon="🏭"
          />
          <ModuleCard
            title="Dashboard"
            description="View analytics and business insights"
            href="/dashboard"
            icon="📊"
          />
        </div>

        <div className="text-center mt-16">
          <Link
            href="/login"
            className="inline-block bg-blue-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-blue-700 transition-colors"
          >
            Login to Continue
          </Link>
        </div>
      </div>
    </div>
  );
}

function ModuleCard({
  title,
  description,
  href,
  icon,
}: {
  title: string;
  description: string;
  href: string;
  icon: string;
}) {
  return (
    <Link href={href}>
      <div className="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-lg hover:shadow-xl transition-shadow cursor-pointer border border-gray-200 dark:border-gray-700">
        <div className="text-4xl mb-4">{icon}</div>
        <h2 className="text-2xl font-semibold mb-2 text-gray-900 dark:text-white">
          {title}
        </h2>
        <p className="text-gray-600 dark:text-gray-300">{description}</p>
      </div>
    </Link>
  );
}
