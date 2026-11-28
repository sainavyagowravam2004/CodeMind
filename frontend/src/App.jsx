
import { useState } from "react";
import api from "./api";
import {
  Activity, Code2, Brain, GitBranch, FileText, MessageSquare,
  FolderKanban, Database, LogOut, Menu, X, Send, Upload,
  ShieldCheck, Sparkles, ChevronRight
} from "lucide-react";
import "./App.css";

const menu = [
  { id: "overview", label: "Overview", icon: Activity },
  { id: "analysis", label: "Code Analysis", icon: Code2 },
  { id: "ai", label: "AI Code Review", icon: Brain },
  { id: "github", label: "GitHub Analysis", icon: GitBranch },
  { id: "projects", label: "Projects", icon: FolderKanban },
  { id: "repositories", label: "Repositories", icon: Database },
  { id: "interview", label: "Interview Prep", icon: MessageSquare },
  { id: "resume", label: "Resume Skills", icon: FileText },
];

function App() {
  const [page, setPage] = useState("overview");
  const [user, setUser] = useState(() => {
    try { return JSON.parse(localStorage.getItem("codemind_user")); }
    catch { return null; }
  });
  const [authMode, setAuthMode] = useState("login");
  const [mobileMenu, setMobileMenu] = useState(false);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [result, setResult] = useState(null);

  const [auth, setAuth] = useState({ name: "", email: "", password: "" });
  const [code, setCode] = useState("");
  const [github, setGithub] = useState({ owner: "", repo: "", path: "" });
  const [project, setProject] = useState({ name: "" });
  const [repository, setRepository] = useState({ name: "", github_url: "" });
  const [interview, setInterview] = useState({
    topic: "Python", difficulty: "Beginner", count: 5
  });
  const [answer, setAnswer] = useState({ question: "", answer: "" });

  const [resumeFile, setResumeFile] = useState(null);
  const [resumeId, setResumeId] = useState("");

  const userId = user?.id || user?.user_id;

  const notify = (text) => setMessage(text);

  async function execute(action) {
    setLoading(true);
    setMessage("");
    setResult(null);
    try {
      const response = await action();
      setResult(response.data);
      notify("Request completed successfully.");
    } catch (error) {
      const detail = error.response?.data?.detail;
      notify(typeof detail === "string" ? detail :
        detail ? JSON.stringify(detail) :
        error.message || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  async function handleAuth(e) {
    e.preventDefault();
    await execute(async () => {
      const endpoint = authMode === "login" ? "/users/login" : "/users/register";
      const payload = authMode === "login"
        ? { email: auth.email, password: auth.password }
        : auth;

      const response = await api.post(endpoint, payload);

      if (authMode === "login") {
        const data = response.data;
        const account = data.user || data;
        setUser(account);
        localStorage.setItem("codemind_user", JSON.stringify(account));
        setPage("overview");
      }
      return response;
    });
  }

  function logout() {
    setUser(null);
    localStorage.removeItem("codemind_user");
    setResult(null);
    setPage("overview");
  }

  function showResult(data) {
    return (
      <div className="result-panel">
        <h3><Sparkles size={18} /> Result</h3>
        <pre>{JSON.stringify(data, null, 2)}</pre>
      </div>
    );
  }

  function runCodeAnalysis() {
  execute(() => api.post("/analysis/python", { code }));
}
 

  function runAIReview() {
  execute(() =>
    api.post(
      "/analysis/python/ai-review",
      { code },
      { timeout: 40000 }
    )
  );
}
  function runGitHub(path) {
  const payload = path
    ? {
        owner: github.owner,
        repo: github.repo,
        path: path,
      }
    : {
        owner: github.owner,
        repo: github.repo,
      };

  const endpoint = path
    ? "/github/analyze-file"
    : "/github/analyze-repository";

  execute(() => api.post(endpoint, payload));
}
  

  function createProject(e) {
    e.preventDefault();
    execute(() => api.post("/projects/", project));
  }

  function createRepository(e) {
    e.preventDefault();
    execute(() => api.post("/repositories/", repository));
  }

  function generateQuestions(e) {
    e.preventDefault();
    execute(() => api.post("/interview/generate-questions", {
      ...interview,
      count: Number(interview.count),
    }));
  }

  function evaluateAnswer(e) {
    e.preventDefault();
    execute(() => api.post("/interview/evaluate-answer", answer));
  }

  async function uploadResume(e) {
    e.preventDefault();
    if (!resumeFile) return notify("Please select a resume file.");
    if (!userId) return notify("Your login response did not contain a user ID.");

    const formData = new FormData();
    formData.append("file", resumeFile);

    await execute(() => api.post(
      `/resumes/upload?user_id=${userId}`,
      formData,
      { headers: { "Content-Type": "multipart/form-data" } }
    ));
  }

  function extractSkills(e) {
    e.preventDefault();
    if (!userId) return notify("Your login response did not contain a user ID.");
    if (!resumeId) return notify("Enter the resume ID returned after upload.");

    execute(() => api.post(
      `/resumes/${resumeId}/extract-skills?user_id=${userId}`
    ));
  }

  if (!user) {
    return (
      <div className="auth-screen">
        <div className="auth-card">
          <div className="brand-logo"><Code2 size={28} /></div>
          <h1>CodeMind<span>.</span></h1>
          <p className="muted">AI-powered software engineering intelligence</p>
          <div className="auth-tabs">
            <button className={authMode === "login" ? "active" : ""}
              onClick={() => { setAuthMode("login"); setMessage(""); }}>
              Login
            </button>
            <button className={authMode === "register" ? "active" : ""}
              onClick={() => { setAuthMode("register"); setMessage(""); }}>
              Register
            </button>
          </div>
          <form onSubmit={handleAuth}>
            {authMode === "register" && (
              <input required minLength="2" placeholder="Full name"
                value={auth.name}
                onChange={e => setAuth({ ...auth, name: e.target.value })} />
            )}
            <input required type="email" placeholder="Email address"
              value={auth.email}
              onChange={e => setAuth({ ...auth, email: e.target.value })} />
            <input required minLength="8" type="password" placeholder="Password"
              value={auth.password}
              onChange={e => setAuth({ ...auth, password: e.target.value })} />
            <button className="primary-btn full-btn" disabled={loading}>
              {loading ? "Please wait..." : authMode === "login" ? "Sign in" : "Create account"}
            </button>
          </form>
          {message && <p className="message">{message}</p>}
          <p className="auth-foot">Secure developer workspace</p>
        </div>
      </div>
    );
  }

  const current = menu.find(item => item.id === page);

  return (
    <div className="app-shell">
      <aside className={`sidebar ${mobileMenu ? "show" : ""}`}>
        <div className="side-brand">
          <div className="brand-logo small"><Code2 size={22} /></div>
          <span>CodeMind<span className="dot">.</span></span>
          <button className="close-menu" onClick={() => setMobileMenu(false)}><X /></button>
        </div>

        <div className="nav-caption">WORKSPACE</div>
        <nav>
          {menu.map(item => {
            const Icon = item.icon;
            return (
              <button key={item.id}
                className={`nav-item ${page === item.id ? "selected" : ""}`}
                onClick={() => { setPage(item.id); setResult(null); setMessage(""); setMobileMenu(false); }}>
                <Icon size={18} />
                <span>{item.label}</span>
                {page === item.id && <ChevronRight size={16} />}
              </button>
            );
          })}
        </nav>

        <div className="sidebar-bottom">
          <div className="secure-tag"><ShieldCheck size={17} /> Developer workspace</div>
          <button className="logout-btn" onClick={logout}><LogOut size={17} /> Sign out</button>
        </div>
      </aside>

      {mobileMenu && <div className="mobile-overlay" onClick={() => setMobileMenu(false)} />}

      <main className="main-area">
        <header className="topbar">
          <button className="menu-toggle" onClick={() => setMobileMenu(true)}><Menu /></button>
          <div className="breadcrumb">Workspace <span>/</span> {current?.label}</div>
          <div className="user-chip">
            <div className="avatar">{(user.name || user.email || "U")[0].toUpperCase()}</div>
            <span>{user.name || user.email || "Developer"}</span>
          </div>
        </header>

        <section className="content">
          <div className="page-heading">
            <div>
              <p className="eyebrow">CODEMIND WORKSPACE</p>
              <h1>{page === "overview" ? "Welcome back" : current?.label}</h1>
              <p className="muted">
                {page === "overview"
                  ? "Your AI-powered software engineering workspace."
                  : "Use the tools below to work with your development data."}
              </p>
            </div>
            <div className="status-pill"><span /> API workspace</div>
          </div>

          {message && (
            <div className={`notice ${result ? "success" : "error"}`}>{message}</div>
          )}

          {page === "overview" && (
            <>
              <div className="welcome-banner">
                <div>
                  <div className="banner-label"><Sparkles size={15} /> INTELLIGENT DEVELOPMENT</div>
                  <h2>Build better code with AI.</h2>
                  <p>Analyze Python, review code, inspect GitHub repositories and prepare for interviews.</p>
                  <button className="banner-btn" onClick={() => setPage("analysis")}>Start analyzing <ChevronRight size={17} /></button>
                </div>
                <div className="banner-icon"><Brain size={100} /></div>
              </div>

              <h2 className="section-title">Your tools</h2>
              <div className="feature-grid">
                {menu.slice(1).map(item => {
                  const Icon = item.icon;
                  return (
                    <button className="feature-card" key={item.id} onClick={() => setPage(item.id)}>
                      <div className="feature-icon"><Icon size={22} /></div>
                      <h3>{item.label}</h3>
                      <p>Open tool and get started</p>
                      <ChevronRight className="feature-arrow" size={18} />
                    </button>
                  );
                })}
              </div>
            </>
          )}

          {page === "analysis" && (
            <div className="tool-card">
              <h2><Code2 /> Python Code Analysis</h2>
              <p className="muted">
  Analyze Python syntax, detect issues and inspect code quality using static analysis.
</p>
              <label>Paste your Python code</label>
              <textarea className="code-editor" value={code}
                onChange={e => setCode(e.target.value)}
                placeholder={"def hello():\n    print('Hello, CodeMind!')"} />
              <button className="primary-btn" disabled={loading || !code.trim()} onClick={runCodeAnalysis}>
                {loading ? "Analyzing..." : "Analyze Python code"} <Send size={16} />
              </button>
              {result && showResult(result)}
            </div>
          )}

          {page === "ai" && (
            <div className="tool-card">
              <h2><Brain /> AI Code Review</h2>
              <p className="muted">Get AI-generated feedback, improvement suggestions and code quality insights.</p>
              <label>Code to review</label>
              <textarea className="code-editor" value={code}
                onChange={e => setCode(e.target.value)}
                placeholder={"def calculate_total(items):\n    return sum(items)"} />
              <button className="primary-btn" disabled={loading || !code.trim()} onClick={runAIReview}>
                {loading ? "Reviewing..." : "Generate AI review"} <Sparkles size={16} />
              </button>
              {result && showResult(result)}
            </div>
          )}

          {page === "github" && (
            <div className="tool-card">
              <h2><GitBranch /> GitHub Repository Intelligence</h2>
              <p className="muted">Analyze a public GitHub repository or review an individual file.</p>
              <label>Repository owner</label>
              <input placeholder="e.g. octocat" value={github.owner}
                onChange={e => setGithub({ ...github, owner: e.target.value })} />
              <label>Repository name</label>
              <input placeholder="e.g. hello-world" value={github.repo}
                onChange={e => setGithub({ ...github, repo: e.target.value })} />
              <label>File path (optional for file review)</label>
              <input placeholder="e.g. main.py" value={github.path}
                onChange={e => setGithub({ ...github, path: e.target.value })} />
              <div className="button-row">
                <button className="primary-btn" disabled={loading || !github.owner || !github.repo}
                  onClick={() => runGitHub("")}>Analyze repository <GitBranch size={16} /></button>
                <button className="secondary-btn" disabled={loading || !github.owner || !github.repo || !github.path}
                  onClick={() => runGitHub(github.path)}>Review file</button>
              </div>
              {result && showResult(result)}
            </div>
          )}

          {page === "projects" && (
            <div className="tool-card">
              <h2><FolderKanban /> Create a project</h2>
              <p className="muted">Create and organize a development project.</p>
              <form onSubmit={createProject}>
                <label>Project name</label>
                <input required placeholder="e.g. AI Code Assistant"
                  value={project.name}
                  onChange={e => setProject({ name: e.target.value })} />
                <button className="primary-btn" disabled={loading}>
                  {loading ? "Creating..." : "Create project"}
                </button>
              </form>
              {result && showResult(result)}
            </div>
          )}

          {page === "repositories" && (
            <div className="tool-card">
              <h2><Database /> Add a repository</h2>
              <p className="muted">Register a GitHub repository in your workspace.</p>
              <form onSubmit={createRepository}>
                <label>Repository name</label>
                <input required placeholder="e.g. CodeMind"
                  value={repository.name}
                  onChange={e => setRepository({ ...repository, name: e.target.value })} />
                <label>GitHub URL</label>
                <input required type="url" placeholder="https://github.com/owner/repository"
                  value={repository.github_url}
                  onChange={e => setRepository({ ...repository, github_url: e.target.value })} />
                <button className="primary-btn" disabled={loading}>
                  {loading ? "Saving..." : "Add repository"}
                </button>
              </form>
              {result && showResult(result)}
            </div>
          )}

          {page === "interview" && (
            <div className="tool-card">
              <h2><MessageSquare /> AI Interview Preparation</h2>
              <p className="muted">Generate practice questions and evaluate your answers.</p>
              <form onSubmit={generateQuestions}>
                <label>Topic</label>
                <input required value={interview.topic}
                  onChange={e => setInterview({ ...interview, topic: e.target.value })} />
                <label>Difficulty</label>
                <select value={interview.difficulty}
                  onChange={e => setInterview({ ...interview, difficulty: e.target.value })}>
                  <option>Beginner</option><option>Intermediate</option><option>Advanced</option>
                </select>
                <label>Number of questions (1–10)</label>
                <input type="number" min="1" max="10" value={interview.count}
                  onChange={e => setInterview({ ...interview, count: e.target.value })} />
                <button className="primary-btn" disabled={loading}>Generate questions</button>
              </form>
              {result && showResult(result)}
              <div className="inner-divider" />
              <h3>Evaluate an answer</h3>
              <form onSubmit={evaluateAnswer}>
                <label>Interview question</label>
                <textarea value={answer.question}
                  onChange={e => setAnswer({ ...answer, question: e.target.value })} required />
                <label>Your answer</label>
                <textarea value={answer.answer}
                  onChange={e => setAnswer({ ...answer, answer: e.target.value })} required />
                <button className="secondary-btn" disabled={loading}>Evaluate my answer</button>
              </form>
            </div>
          )}

          {page === "resume" && (
            <div className="tool-card">
              <h2><FileText /> Resume Skill Intelligence</h2>
              <p className="muted">Upload your resume and extract skills using the backend skill extraction service.</p>
              <form onSubmit={uploadResume}>
                <label>Select resume (PDF)</label>
                <div className="upload-box">
                  <Upload size={28} />
                  <input type="file" accept=".pdf" onChange={e => setResumeFile(e.target.files[0])} />
                  {resumeFile && <p>{resumeFile.name}</p>}
                </div>
                <button className="primary-btn" disabled={loading || !resumeFile}>
                  {loading ? "Uploading..." : "Upload resume"}
                </button>
              </form>
              {result && showResult(result)}
              <div className="inner-divider" />
              <h3>Extract resume skills</h3>
              <form onSubmit={extractSkills}>
                <label>Resume ID (from upload response)</label>
                <input required type="number" value={resumeId}
                  onChange={e => setResumeId(e.target.value)} placeholder="Enter resume ID" />
                <button className="secondary-btn" disabled={loading}>Extract skills</button>
              </form>
            </div>
          )}

          <footer>CodeMind · AI Software Engineering Intelligence Platform</footer>
        </section>
      </main>
    </div>
  );
}

export default App;
