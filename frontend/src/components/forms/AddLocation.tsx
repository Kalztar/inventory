import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from "@/components/ui/dialog";
import { Plus } from "lucide-react";
import { locationsApi } from "@/lib/api"; // 👈 implement create/list endpoints in your API client

export default function AddLocations({ token, onSuccess }: { token: string; onSuccess: () => void }) {
  const [formData, setFormData] = useState({
    name: "",
    building: "",
    floor: "",
    room: "",
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await locationsApi.create(token, formData); // 👈 implement this in your FastAPI client
      onSuccess(); // refresh list after success
    } catch (err) {
      console.error("Failed to add location:", err);
    }
  };

  return (
    <Dialog>
      <DialogTrigger asChild>
        <Button>
          <Plus className="mr-2 h-4 w-4" />
          Add Location
        </Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Add Location</DialogTitle>
        </DialogHeader>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <Label htmlFor="name">Name</Label>
            <Input id="name" name="name" value={formData.name} onChange={handleChange} required />
          </div>
          <div>
            <Label htmlFor="building">Building</Label>
            <Input id="building" name="building" value={formData.building} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="floor">Floor</Label>
            <Input id="floor" name="floor" value={formData.floor} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="room">Room</Label>
            <Input id="room" name="room" value={formData.room} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="province">Province</Label>
            <Input id="province" name="province" value={formData.province} onChange={handleChange} />
          </div>
          <div>
            <Label htmlFor="island">Island</Label>
            <Input id="island" name="island" value={formData.island} onChange={handleChange} />
          </div>
          <Button type="submit">Save Location</Button>
        </form>
      </DialogContent>
    </Dialog>
  );
}
