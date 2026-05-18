import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { StatusBadge } from '@/components/dashboard/StatusBadge';
import { DataTable, Column } from '@/components/ui/data-table';
import { Input } from '@/components/ui/input';
import { inventoryApi, InventoryItem } from '@/lib/api';
import { Search, Package } from 'lucide-react';
import { format } from 'date-fns';

// import your form component
import AddInventoryForm from '@/components/forms/AddInventoryForm';

export default function Inventory() {
  const { token } = useAuth();
  const [items, setItems] = useState<InventoryItem[]>([]);
  const [filteredItems, setFilteredItems] = useState<InventoryItem[]>([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [isLoading, setIsLoading] = useState(true);

  const fetchData = async () => {
    if (!token) return;
    try {
      const response = await inventoryApi.list(token, 0, 100);
      setItems(response.items ?? []);
      setFilteredItems(response.items ?? []);
    } catch (error) {
      console.error('Failed to fetch inventory:', error);
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, [token]);

  useEffect(() => {
    const query = searchQuery.toLowerCase();
    setFilteredItems(
      items.filter(
        (item) =>
          item.name.toLowerCase().includes(query) ||
          item.serial_number.toLowerCase().includes(query) ||
          item.type.toLowerCase().includes(query)
      )
    );
  }, [searchQuery, items]);

  const columns: Column<InventoryItem>[] = [
    {
      header: 'Item',
      cell: (item) => (
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10 text-primary">
            <Package className="h-5 w-5" />
          </div>
          <div>
            <p className="font-medium text-foreground">{item.name}</p>
            <p className="text-sm text-muted-foreground">{item.serial_number}</p>
          </div>
        </div>
      ),
    },
    { header: 'Type', accessorKey: 'type' },
    {
      header: 'Category',
      cell: (item) => item.category?.name || '-',
    },
    {
      header: 'Status',
      cell: (item) => <StatusBadge status={item.status} />,
    },
    {
      header: 'Purchase Date',
      cell: (item) => format(new Date(item.purchase_date), 'MMM d, yyyy'),
    },
  ];

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold text-foreground">Inventory</h1>
            <p className="text-muted-foreground mt-1">
              Manage your inventory items
            </p>
          </div>

          {/* Replace plain button with form trigger */}
          <AddInventoryForm token={token} onSuccess={fetchData} />
        </div>

        {/* Search */}
        <div className="relative max-w-md">
          <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
          <Input
            placeholder="Search by name, serial number, or type..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="pl-10"
          />
        </div>

        {/* Table */}
        {isLoading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-pulse text-muted-foreground">
              Loading inventory...
            </div>
          </div>
        ) : (
          <DataTable
            columns={columns}
            data={filteredItems ?? []}
            emptyMessage="No inventory items found"
          />
        )}
      </div>
    </DashboardLayout>
  );
}

