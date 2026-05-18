import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Label } from "@/components/ui/label";
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from "@/components/ui/dialog";
import { Plus } from "lucide-react";
import { inventoryApi } from "@/lib/api";

export default function AddInventoryForm({ token, onSuccess }: { token: string; onSuccess: () => void }) {
  const [formData, setFormData] = useState({
    serial_number: "",
    name: "",
    description: "",
    type: "",
    status: "",
    purchase_date: "",
    used_date: "",
    returned_date: "",
    location_id: "",
    assigned_user_id: "",
    category_id: "",
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await inventoryApi.create(token, formData);
      onSuccess();
    } catch (err) {
      console.error("Failed to add item:", err);
    }
  };

  return (
    <Dialog>
      <DialogTrigger asChild>
        <Button>
          <Plus className="mr-2 h-4 w-4" />
          Add Item
        </Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Add Inventory Item</DialogTitle>
        </DialogHeader>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <Label htmlFor="serial_number">Serial Number</Label>
            <Input id="serial_number" name="serial_number" value={formData.serial_number} onChange={handleChange} required />
          </div>
          <div>
            <Label htmlFor="name">Name</Label>
            <Input id="name" name="name" value={formData.name} onChange={handleChange} required />
          </div>
          <div>
            <Label htmlFor="description">Description</Label>
            <Textarea id="description" name="description" value={formData.description} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="type">Type</Label>
            <Input id="type" name="type" value={formData.type} onChange={handleChange} required />
          </div>
          <div>
            <Label htmlFor="status">Status</Label>
            <Input id="status" name="status" value={formData.status} onChange={handleChange} required />
          </div>
          <div>
            <Label htmlFor="purchase_date">Purchase Date</Label>
            <Input type="date" id="purchase_date" name="purchase_date" value={formData.purchase_date} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="used_date">Used Date</Label>
            <Input type="date" id="used_date" name="used_date" value={formData.used_date} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="returned_date">Returned Date</Label>
            <Input type="date" id="returned_date" name="returned_date" value={formData.returned_date} onChange={handleChange} />
          </div>
          {/* Foreign keys could be dropdowns populated from API */}
          <Button type="submit">Save Item</Button>
        </form>
      </DialogContent>
    </Dialog>
  );
}
