import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { StatCard } from '@/components/dashboard/StatCard';
import { StatusBadge } from '@/components/dashboard/StatusBadge';
import { DataTable, Column } from '@/components/ui/data-table';
import { inventoryApi, maintenanceApi, InventoryItem, MaintenanceRecord } from '@/lib/api';
import { Package, Users, Wrench, AlertTriangle, Calendar } from 'lucide-react';
import { format } from 'date-fns';

export default function Dashboard() {
  const { token } = useAuth();
  const [stats, setStats] = useState({
    totalItems: 0,
    availableItems: 0,
    maintenanceDue: 0,
    assignedItems: 0,
  });
  const [recentItems, setRecentItems] = useState<InventoryItem[]>([]);
  const [upcomingMaintenance, setUpcomingMaintenance] = useState<MaintenanceRecord[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      if (!token) return;
      
      try {
        const [inventoryRes, maintenanceRes] = await Promise.all([
          inventoryApi.list(token, 0, 100),
          maintenanceApi.list(token, 0, 10),
        ]);

        const items = inventoryRes.items ?? [];
        const maintenanceItems = maintenanceRes.items ?? [];
        setRecentItems(items.slice(0, 5));
        setUpcomingMaintenance(maintenanceItems.slice(0, 5));

        setStats({
        totalItems: inventoryRes.total ?? 0,
        availableItems: items.filter((i) => i.status?.toLowerCase() === 'available').length,
        maintenanceDue: maintenanceItems.filter(
          (m) => m.status?.toLowerCase() === 'pending' || m.status?.toLowerCase() === 'scheduled'
        ).length,
        assignedItems: items.filter((i) => i.assigned_user_id).length,
      });


      } catch (error) {
        console.error('Failed to fetch dashboard data:', error);
      } finally {
        setIsLoading(false);
      }
    }

    fetchData();
  }, [token]);

  const inventoryColumns: Column<InventoryItem>[] = [
    { header: 'Name', accessorKey: 'name' },
    { header: 'Serial Number', accessorKey: 'serial_number' },
    { header: 'Type', accessorKey: 'type' },
    {
      header: 'Status',
      cell: (item) => <StatusBadge status={item.status} />,
    },
    {
      header: 'Purchase Date',
      cell: (item) => format(new Date(item.purchase_date), 'MMM d, yyyy'),
    },
  ];

  const maintenanceColumns: Column<MaintenanceRecord>[] = [
    { header: 'Type', accessorKey: 'maintenance_type' },
    { header: 'Performed By', accessorKey: 'performed_by' },
    {
      header: 'Date',
      cell: (item) => format(new Date(item.maintenance_date), 'MMM d, yyyy'),
    },
    {
      header: 'Status',
      cell: (item) => <StatusBadge status={item.status} />,
    },
    {
      header: 'Next Due',
      cell: (item) =>
        item.next_due_date ? format(new Date(item.next_due_date), 'MMM d, yyyy') : '-',
    },
  ];

  if (isLoading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-pulse text-muted-foreground">Loading dashboard...</div>
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout>
      <div className="space-y-8">
        {/* Header */}
        <div>
          <h1 className="text-2xl font-bold text-foreground">Dashboard</h1>
          <p className="text-muted-foreground mt-1">
            Overview of your inventory management system
          </p>
        </div>

        {/* Stats Grid */}
        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
          <StatCard
            title="Total Items"
            value={stats.totalItems}
            icon={<Package className="h-6 w-6" />}
          />
          <StatCard
            title="Available"
            value={stats.availableItems}
            icon={<Users className="h-6 w-6" />}
          />
          <StatCard
            title="Assigned"
            value={stats.assignedItems}
            icon={<Calendar className="h-6 w-6" />}
          />
          <StatCard
            title="Maintenance Due"
            value={stats.maintenanceDue}
            icon={<AlertTriangle className="h-6 w-6" />}
          />
        </div>

        {/* Tables */}
        <div className="grid gap-6 lg:grid-cols-2">
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-semibold text-foreground">Recent Inventory</h2>
            </div>
            <DataTable
              columns={inventoryColumns}
              data={recentItems}
              emptyMessage="No inventory items found"
            />
          </div>

          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <h2 className="text-lg font-semibold text-foreground">Upcoming Maintenance</h2>
            </div>
            <DataTable
              columns={maintenanceColumns}
              data={upcomingMaintenance}
              emptyMessage="No maintenance records found"
            />
          </div>
        </div>
      </div>
    </DashboardLayout>
  );
}
