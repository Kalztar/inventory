import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { StatusBadge } from '@/components/dashboard/StatusBadge';
import { DataTable, Column } from '@/components/ui/data-table';
import { Button } from '@/components/ui/button';
import { maintenanceApi, MaintenanceRecord } from '@/lib/api';
import { Plus, Wrench } from 'lucide-react';
import { format } from 'date-fns';

export default function Maintenance() {
  const { token } = useAuth();
  const [records, setRecords] = useState<MaintenanceRecord[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      if (!token) return;
      try {
        const response = await maintenanceApi.list(token, 0, 100);
        setRecords(response.items);
      } catch (error) {
        console.error('Failed to fetch maintenance records:', error);
      } finally {
        setIsLoading(false);
      }
    }
    fetchData();
  }, [token]);

  const columns: Column<MaintenanceRecord>[] = [
    {
      header: 'Maintenance',
      cell: (item) => (
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-warning/10 text-warning">
            <Wrench className="h-5 w-5" />
          </div>
          <div>
            <p className="font-medium text-foreground">{item.maintenance_type}</p>
            <p className="text-sm text-muted-foreground">Item #{item.inventory_item_id}</p>
          </div>
        </div>
      ),
    },
    { header: 'Performed By', accessorKey: 'performed_by' },
    {
      header: 'Date',
      cell: (item) => format(new Date(item.maintenance_date), 'MMM d, yyyy'),
    },
    {
      header: 'Next Due',
      cell: (item) =>
        item.next_due_date ? format(new Date(item.next_due_date), 'MMM d, yyyy') : '-',
    },
    {
      header: 'Status',
      cell: (item) => <StatusBadge status={item.status} />,
    },
  ];

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold text-foreground">Maintenance</h1>
            <p className="text-muted-foreground mt-1">Schedule and track maintenance activities</p>
          </div>
          <Button>
            <Plus className="mr-2 h-4 w-4" />
            Schedule Maintenance
          </Button>
        </div>

        {/* Table */}
        {isLoading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-pulse text-muted-foreground">Loading maintenance records...</div>
          </div>
        ) : (
          <DataTable
            columns={columns}
            data={records}
            emptyMessage="No maintenance records found"
          />
        )}
      </div>
    </DashboardLayout>
  );
}
