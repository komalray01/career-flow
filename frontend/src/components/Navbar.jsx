import { Rocket, User } from "lucide-react";
import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <header className="navbar">
      <Link to="/" className="brand">
        <Rocket size={20} />
        <span>PlacePilot</span>
      </Link>
      <div className="avatar" title="Profile (decorative)">
        <User size={18} />
      </div>
    </header>
  );
}