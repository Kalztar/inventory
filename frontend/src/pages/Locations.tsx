import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { DataTable, Column } from '@/components/ui/data-table';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { locationsApi, Location } from '@/lib/api';
import { Plus, Search, MapPin } from 'lucide-react';
import AddLocations from '@/components/forms/AddLocation';

export default function Locations() {
  const { token } = useAuth();
  const [locations, setLocations] = useState<Location[]>([]);
  const [filteredLocations, setFilteredLocations] = useState<Location[]>([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [isLoading, setIsLoading] = useState(true);

    const fetchLocations = async () => {
      if (!token) return;
      try {
        const response = await locationsApi.list(token, 0, 100);
        setLocations(response.items ?? []);
        setFilteredLocations(response.items ?? []);
      } catch (error) {
        console.error('Failed to fetch locations:', error);
      } finally {
        setIsLoading(false);
      }
    };

  useEffect(() => {
    fetchLocations();
  }, [token]);

  useEffect(() => {
    const query = searchQuery.toLowerCase();
    setFilteredLocations(
      locations.filter(
        (loc) =>
          loc.name.toLowerCase().includes(query) ||
          (loc.description && loc.description.toLowerCase().includes(query))
      )
    );
  }, [searchQuery, locations]);

  const columns: Column<Location>[] = [
    {
      header: 'Location',
      cell: (loc) => (
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10 text-primary">
            <MapPin className="h-5 w-5" />
          </div>
          <div>
            <p className="font-medium text-foreground">{loc.name}</p>
          </div>
        </div>
      ),
    },
    {
      header: 'Description',
      cell: (loc) => loc.description || '-',
    },
  ];

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold text-foreground">Locations</h1>
            <p className="text-muted-foreground mt-1">Manage storage locations</p>
          </div>
          <AddLocations token={token} onSuccess={fetchLocations} />
        </div>

        {/* Search */}
        <div className="relative max-w-md">
          <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
          <Input
            placeholder="Search locations..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="pl-10"
          />
        </div>

        {/* Table */}
        {isLoading ? (
          <div className="flex items-center justify-center h-64">
            <div className="animate-pulse text-muted-foreground">Loading locations...</div>
          </div>
        ) : (
          <DataTable
            columns={columns}
            data={filteredLocations}
            emptyMessage="No locations found"
          />
        )}
      </div>
    </DashboardLayout>
  );
}
