import { ArrowRight, Briefcase, CalendarDays, Flame, FolderKanban, Plus, Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import Modal from "../components/Modal";
import { dayOf, formatDate, monthOf } from "../utils";

export default function Dashboard() {
  const [leads, setLeads] = useState([]);
  const [deadlines, setDeadlines] = useState([]);
  const [modal, setModal] = useState(null); // "lead" | "deadline" | null
  const [form, setForm] = useState({});
  const [formError, setFormError] = useState("");
  const [pageError, setPageError] = useState("");

  useEffect(() => {
    api.get("/leads").then(setLeads).catch((e) => setPageError(e.message));
    api.get("/deadlines").then(setDeadlines).catch((e) => setPageError(e.message));
  }, []);

  const openModal = (type) => {
    setForm({});
    setFormError("");
    setModal(type);
  };
  const onChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const submit = async (e) => {
    e.preventDefault();
    try {
      if (modal === "lead") {
        const created = await api.post("/leads", {
          company: form.company,
          role: form.role,
          deadline: form.deadline || null,
        });
        setLeads((prev) => [...prev, created]);
      } else {
        const created = await api.post("/deadlines", {
          title: form.title,
          company: form.company || "",
          due_date: form.due_date,
        });
        setDeadlines((prev) => [...prev, created].sort((a, b) => a.due_date.localeCompare(b.due_date)));
      }
      setModal(null);
    } catch (err) {
      setFormError(err.message);
    }
  };

  const removeLead = async (id) => {
    try {
      await api.del(`/leads/${id}`);
      setLeads((prev) => prev.filter((l) => l.id !== id));
    } catch (err) {
      setPageError(err.message);
    }
  };

  const removeDeadline = async (id) => {
    try {
      await api.del(`/deadlines/${id}`);
      setDeadlines((prev) => prev.filter((d) => d.id !== id));
    } catch (err) {
      setPageError(err.message);
    }
  };

  return (
    <>
      <section className="hero">
        <h1>Welcome back!</h1>
        <p>Keep track of your placement journey.</p>
      </section>

      {pageError && <div className="error">{pageError}</div>}

      <section className="nav-cards">
        <Link to="/applications" className="nav-card">
          <div className="nav-icon"><Briefcase size={26} /></div>
          <div>
            <h2>Application Tracker</h2>
            <p>Move applications across Applied, OA, Interview, Offer and Rejected.</p>
          </div>
          <ArrowRight className="nav-arrow" size={22} />
        </Link>
        <Link to="/projects" className="nav-card">
          <div className="nav-icon"><FolderKanban size={26} /></div>
          <div>
            <h2>Project Tracker</h2>
            <p>Keep your GitHub links and tech stacks in one place.</p>
          </div>
          <ArrowRight className="nav-arrow" size={22} />
        </Link>
      </section>

      <section className="panels">
        <div className="panel">
          <div className="panel-header">
            <h2><Flame size={18} /> Hot Leads</h2>
            <button className="icon-btn accent" onClick={() => openModal("lead")} aria-label="Add lead">
              <Plus size={18} />
            </button>
          </div>
          {leads.length === 0 && <p className="empty">No saved opportunities yet. Click + to add one.</p>}
          {leads.map((lead) => (
            <div className="list-item" key={lead.id}>
              <div>
                <strong>{lead.company}</strong>
                <span className="muted">{lead.role}</span>
              </div>
              <div className="item-right">
                {lead.deadline && <span className="pill">Due {formatDate(lead.deadline)}</span>}
                <button className="icon-btn danger" onClick={() => removeLead(lead.id)} aria-label="Remove lead">
                  <Trash2 size={16} />
                </button>
              </div>
            </div>
          ))}
        </div>

        <div className="panel">
          <div className="panel-header">
            <h2><CalendarDays size={18} /> Upcoming Deadlines</h2>
            <button className="icon-btn accent" onClick={() => openModal("deadline")} aria-label="Add deadline">
              <Plus size={18} />
            </button>
          </div>
          {deadlines.length === 0 && <p className="empty">Nothing coming up. Click + to add a date.</p>}
          {deadlines.map((d) => (
            <div className="list-item" key={d.id}>
              <div className="date-box">
                <strong>{dayOf(d.due_date)}</strong>
                <span>{monthOf(d.due_date)}</span>
              </div>
              <div className="grow">
                <strong>{d.title}</strong>
                {d.company && <span className="muted">{d.company}</span>}
              </div>
              <div className="item-right">
                <span className="pill">Upcoming</span>
                <button className="icon-btn danger" onClick={() => removeDeadline(d.id)} aria-label="Remove deadline">
                  <Trash2 size={16} />
                </button>
              </div>
            </div>
          ))}
        </div>
      </section>

      {modal && (
        <Modal title={modal === "lead" ? "Add Hot Lead" : "Add Deadline"} onClose={() => setModal(null)}>
          <form onSubmit={submit}>
            {modal === "lead" ? (
              <>
                <label>Company
                  <input name="company" value={form.company || ""} onChange={onChange} required autoFocus />
                </label>
                <label>Job role
                  <input name="role" value={form.role || ""} onChange={onChange} required />
                </label>
                <label>Deadline (optional)
                  <input type="date" name="deadline" value={form.deadline || ""} onChange={onChange} />
                </label>
              </>
            ) : (
              <>
                <label>Title
                  <input name="title" value={form.title || ""} onChange={onChange} required autoFocus />
                </label>
                <label>Company (optional)
                  <input name="company" value={form.company || ""} onChange={onChange} />
                </label>
                <label>Date
                  <input type="date" name="due_date" value={form.due_date || ""} onChange={onChange} required />
                </label>
              </>
            )}
            {formError && <div className="error">{formError}</div>}
            <div className="form-actions">
              <button type="button" className="btn ghost" onClick={() => setModal(null)}>Cancel</button>
              <button type="submit" className="btn primary">Save</button>
            </div>
          </form>
        </Modal>
      )}
    </>
  );
}