import { useCallback, useEffect, useState } from "react";
import axios from "axios";

const api = axios.create({ baseURL: "http://localhost:8000" });
const TABS = ["", "draft", "flagged", "approved", "published"];
const HINTS = {
  draft: "Next: submit it for review",
  flagged: "Cannot be published. Write a new draft.",
  approved: "Next: publish it",
  published: "Public and read-only",
};

export default function App() {
  const [posts, setPosts] = useState([]);
  const [filter, setFilter] = useState("");
  const [title, setTitle] = useState("");
  const [content, setContent] = useState("");
  const [message, setMessage] = useState("");
  const [reading, setReading] = useState(null);
  const length = content.trim().length;

  const showError = (error) => {
    const detail = error.response?.data?.detail;
    setMessage(typeof detail === "string" ? detail : detail ? "Title and content are required" : "Cannot reach the server");
  };

  const load = useCallback(async () => {
    const { data } = await api.get("/posts/", { params: filter ? { status: filter } : {} });
    setPosts(data);
  }, [filter]);

  useEffect(() => {
    load().catch(showError);
  }, [load]);

  const run = async (request, success) => {
    try {
      const { data } = await request();
      setMessage(success(data));
      await load();
    } catch (error) {
      showError(error);
    }
  };

  const createPost = () =>
    run(() => api.post("/posts/", { title, content }), (post) => {
      setTitle("");
      setContent("");
      return `Draft #${post.id} saved. Now submit it for review.`;
    });

  const submit = (id) =>
    run(() => api.post(`/posts/${id}/submit/`), (post) => `Post #${id} ${post.status}`);

  const publish = (id) => run(() => api.patch(`/posts/${id}/publish/`), () => `Post #${id} published`);

  const read = (id) => api.get(`/posts/${id}`).then(({ data }) => setReading(data)).catch(showError);

  if (reading) {
    return (
      <main className="reader card">
        <button onClick={() => setReading(null)}>Back</button>
        <h1>{reading.title}</h1>
        <p>{reading.content}</p>
      </main>
    );
  }

  return (
    <main>
      <header>
        <h1>PostGuard</h1>
        <p>Write → Submit for review → Publish</p>
      </header>
      {message && <p className="message" role="status">{message}</p>}
      <div className="layout">
        <section className="card">
          <h2>New post</h2>
          <input placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} />
          <textarea placeholder="Content" rows={7} value={content} onChange={(e) => setContent(e.target.value)} />
          <small>{length} characters (50 to 2000 needed)</small>
          <button onClick={createPost}>Save draft</button>
          <small>Avoid insults, ALL CAPS and aggressive language.</small>
        </section>

        <section>
          <nav>
            {TABS.map((tab) => (
              <button key={tab} className={tab === filter ? "active" : ""} onClick={() => setFilter(tab)}>
                {tab || "all"}
              </button>
            ))}
          </nav>
          {posts.length === 0 && <p>No posts here yet.</p>}
          {posts.map((post) => (
            <article className="card" key={post.id}>
              <span className={`badge ${post.status}`}>{post.status}</span>
              <h3>{post.title}</h3>
              <p>{post.content}</p>
              {post.flagged_reasons.length > 0 && (
                <ul>{post.flagged_reasons.map((r) => <li key={r}>{r}</li>)}</ul>
              )}
              <footer>
                <small>{HINTS[post.status]}</small>
                {post.status === "draft" && <button onClick={() => submit(post.id)}>Submit</button>}
                {post.status === "approved" && <button onClick={() => publish(post.id)}>Publish</button>}
                {post.status === "published" && <button onClick={() => read(post.id)}>Read</button>}
              </footer>
            </article>
          ))}
        </section>
      </div>
    </main>
  );
}
