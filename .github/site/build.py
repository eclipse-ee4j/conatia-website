"""Generates the pages of the Eclipse Conatia website.

The layout follows the Eclipse Krazo website (https://eclipse-ee4j.github.io/krazo/). The site is published as plain
static files, so the generated pages are committed together with this script. Run it from anywhere:

    python3 .github/site/build.py

The script lives in .github/ because eclipse.dev publishes the whole main branch but refuses every path that
starts with .git, so neither the script nor the Eclipse partials next to it are served as part of the website.

It writes index.html, downloads/index.html, documentation/index.html and certifications/index.html in the root of
the repository. It only needs the Python standard library.
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(os.path.dirname(HERE))


def partial(name):
    """An Eclipse Foundation partial: the header, footer or Google Tag Manager snippet of the Eclipse theme."""
    with open(os.path.join(HERE, "eclipse", name), encoding="utf-8") as f:
        return f.read()

SPEC = "https://jakarta.ee/specifications/agentic-ai/"
SOURCE = "https://github.com/eclipse-ee4j/conatia"
ISSUES = SOURCE + "/issues"
RELEASES = SOURCE + "/releases"
TCK_RUNS = SOURCE + "/actions/workflows/tck.yml?query=branch%3Amain"
TCK_BADGE = SOURCE + "/actions/workflows/tck.yml/badge.svg?branch=main"
PROJECT = "https://projects.eclipse.org/projects/ee4j.conatia"
MAILING_LIST = "https://accounts.eclipse.org/mailing-list/conatia-dev"
WEBSITE_SRC = "https://github.com/eclipse-ee4j/conatia-website"
TITLE = "Eclipse Conatia"
DESCRIPTION = "Eclipse Conatia is an implementation of Jakarta Agentic Artificial Intelligence."

# ---------------------------------------------------------------- Eclipse Foundation header and footer
# Taken from the Eclipse Foundation Jekyll theme (https://github.com/eclipsefdn/jekyll-theme-eclipsefdn), EPL-2.0,
# as the Krazo website renders them. In header.html, {root} is the relative path to the root of the site.

GTM = partial("google-tag-manager.html")
HEADER = partial("header.html")
FOOTER = partial("footer.html")

# ---------------------------------------------------------------- a small Java highlighter (Rouge class names)

JAVA_KW = {"public", "private", "protected", "class", "record", "interface", "void", "return", "new", "static", "final"}
TOKEN = re.compile(r'(?P<c>//[^\n]*)|(?P<s>"(?:\\.|[^"\\])*")|(?P<nd>@\w+)|(?P<w>[A-Za-z_]\w*)|(?P<o>[{}()\[\];.,=<>])|(?P<x>.)', re.S)

def java(code):
    out = []
    for m in TOKEN.finditer(code.strip("\n") + "\n"):
        kind, text = m.lastgroup, html.escape(m.group())
        if kind == "w":
            if m.group() in JAVA_KW:
                kind = "kd"
            elif m.group()[0].isupper():
                kind = "nc"
            elif code[m.end():m.end() + 1] == "(":
                kind = "nf"
            else:
                kind = "n"
        if kind == "x":
            out.append(text)
        else:
            out.append(f'<span class="{kind}">{text}</span>')
    return block("java", "".join(out))

def plain(lang, code):
    return block(lang, html.escape(code.strip("\n") + "\n"))

def block(lang, inner):
    return (f'<div class="language-{lang} highlighter-rouge"><div class="highlight">'
            f'<pre class="highlight"><code>{inner}</code></pre></div></div>')

# ---------------------------------------------------------------- page layout

NAV = [("home", "Overview", ""), ("downloads", "Downloads", "downloads/"),
       ("documentation", "Documentation", "documentation/"), ("compatibility", "Compatibility", "certifications/")]

def page(path, section, title, body, hero=False):
    depth = path.count("/")
    root = "../" * depth or "./"
    full_title = TITLE if title == TITLE else f"{title} · {TITLE}"
    top = HEADER.replace("{root}", root)
    if hero:
        band = f"""  <div class="jumbotron featured-jumbotron margin-bottom-0 conatia-hero">
    <div class="container">
      <div class="row">
        <div class="col-md-20 col-md-offset-2 col-sm-18 col-sm-offset-3">
          <img class="conatia-hero-logo" src="{root}assets/images/conatia-logo.png" width="72" height="72" alt="">
          <h1>{TITLE}</h1>
          <h2>{DESCRIPTION}</h2>
          <p class="conatia-hero-actions">
            <a class="btn btn-huge btn-warning" href="{root}downloads/"><i class="fa fa-download"></i> Get Conatia</a>
            <a class="btn btn-huge conatia-btn-ghost" href="{root}documentation/"><i class="fa fa-book"></i> Read the guide</a>
            <a class="btn btn-huge conatia-btn-ghost" href="{SPEC}"><i class="fa fa-file-text-o"></i> Jakarta Agentic AI</a>
          </p>
        </div>
      </div>
    </div>
  </div>"""
    else:
        band = f"""  <div class="jumbotron featured-jumbotron margin-bottom-0 conatia-band">
    <div class="container">
      <p class="conatia-band-title"><a href="{root}">{TITLE}</a></p>
      <p class="conatia-band-tagline">{DESCRIPTION}</p>
    </div>
  </div>"""
    nav = "\n".join(
        f'      <li{" class=\"active\"" if key == section else ""}><a href="{root}{href}">{label}</a></li>'
        for key, label, href in NAV)
    return f"""<!DOCTYPE html>
<!--
  Eclipse Conatia website: {WEBSITE_SRC}
  Layout after the Eclipse Krazo website and the Eclipse Foundation Jekyll theme
  (https://github.com/eclipsefdn/jekyll-theme-eclipsefdn), EPL-2.0.
-->
<html lang="en-US">
  <head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="{DESCRIPTION}">

    <link href="{root}assets/images/conatia-logo.png" rel="icon" type="image/png"/>
    <link rel="stylesheet" href="https://www.eclipse.org/eclipse.org-common/themes/solstice/public/stylesheets/quicksilver.min.css?v0.0.211">
    <link rel="stylesheet" href="{root}assets/css/style.css">
    <link href="https://fonts.googleapis.com/css2?family=Roboto:ital,wght@0,100;0,300;0,400;0,500;0,700;0,900;1,100;1,300;1,400;1,500;1,700;1,900&display=swap" rel="stylesheet" type="text/css"/>
    <title>{full_title}</title>
{GTM}
  </head>
  <body>
{top}
{band}
</header>

<nav class="conatia-nav hidden-print" aria-label="{TITLE}">
  <div class="container">
    <a class="conatia-nav-brand" href="{root}"><img src="{root}assets/images/conatia-logo.png" width="24" height="24" alt=""> Conatia</a>
    <ul class="conatia-nav-links">
{nav}
      <li class="conatia-nav-external"><a href="{SOURCE}"><i class="fa fa-github"></i> GitHub</a></li>
    </ul>
  </div>
</nav>

    <main id="content">
      <div class="container conatia-content">
{body.replace("{root}", root).strip()}
      </div>
    </main>

<section class="conatia-community hidden-print">
  <div class="container">
    <div class="conatia-community-grid">
      <div>
        <h2><img src="{root}assets/images/conatia-logo.png" width="28" height="28" alt=""> {TITLE}</h2>
        <p>An open source project at the Eclipse Foundation, and an implementation of
          <a href="{SPEC}">Jakarta Agentic Artificial Intelligence</a>.</p>
      </div>
      <div>
        <h3>Project</h3>
        <ul>
          <li><a href="{root}downloads/">Downloads</a></li>
          <li><a href="{root}documentation/">Documentation</a></li>
          <li><a href="{root}certifications/">Compatibility</a></li>
          <li><a href="{RELEASES}">Release notes</a></li>
        </ul>
      </div>
      <div>
        <h3>Get involved</h3>
        <ul>
          <li><a href="{SOURCE}"><i class="fa fa-github"></i> Source code</a></li>
          <li><a href="{ISSUES}"><i class="fa fa-bug"></i> Issue tracker</a></li>
          <li><a href="{MAILING_LIST}"><i class="fa fa-envelope"></i> Mailing list</a></li>
          <li><a href="{PROJECT}"><i class="fa fa-info-circle"></i> Project page</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>

    {FOOTER}

  </body>
</html>
"""

# ---------------------------------------------------------------- shared snippets

AGENT = java("""
@Agent
public class FraudDetectionAgent {

    @Inject
    LargeLanguageModel llm;

    @Trigger
    public void onTransaction(BankTransaction transaction) {}

    @Decision
    public Result checkFraud(BankTransaction transaction) {
        Fraud fraud = llm.query("Is this transaction fraudulent? {}",
                                Fraud.class, transaction);
        return new Result(fraud.suspected(), fraud);
    }

    @Action
    public void alert(Fraud fraud, BankTransaction transaction) { ... }
}
""")

FIRE = java("""
// anywhere in the application
@Inject Event<BankTransaction> transactions;

transactions.fire(transaction);   // runs one workflow
""")

INSTALL = plain("sh", """
mvn install
cp ~/.m2/repository/jakarta/agentic-ai/jakarta.agentic-ai-api/1.0.0-SNAPSHOT/jakarta.agentic-ai-api-1.0.0-SNAPSHOT.jar \\
   $GLASSFISH_HOME/glassfish/modules/autostart/jakarta.agentic-ai-api.jar
cp conatia-core/target/conatia-core-1.0.0-SNAPSHOT.jar \\
   $GLASSFISH_HOME/glassfish/modules/conatia-core.jar
$GLASSFISH_HOME/bin/asadmin create-jvm-options -Dfelix.fileinstall.noInitialDelay=true
$GLASSFISH_HOME/bin/asadmin restart-domain
""")

DEPENDENCY = plain("xml", """
<dependency>
  <groupId>jakarta.agentic-ai</groupId>
  <artifactId>jakarta.agentic-ai-api</artifactId>
  <version>1.0.0-SNAPSHOT</version>
  <scope>provided</scope>
</dependency>
""")

CONFIG = plain("properties", """
# META-INF/microprofile-config.properties
conatia.llm.provider=anthropic
conatia.llm.model=claude-opus-5-5
conatia.llm.system=You review bank transactions for fraud.
""")

STATUS_CARDS = f"""
<div class="conatia-cards">
  <div class="conatia-card conatia-card-release">
    <span class="conatia-tag conatia-tag-incubating"><i class="fa fa-flask"></i> Incubating</span>
    <h2>Eclipse Conatia 1.0</h2>
    <p>Jakarta Agentic AI 1.0 on Eclipse GlassFish 9. Conatia is in development and has no release yet:
      build <code>1.0.0-SNAPSHOT</code> from source and install it in GlassFish.</p>
    <a class="btn btn-primary" href="{{root}}downloads/"><i class="fa fa-download"></i> Get started</a>
    <a class="btn btn-default" href="{{root}}documentation/"><i class="fa fa-book"></i> User guide</a>
    <a class="btn btn-default" href="{SOURCE}"><i class="fa fa-github"></i> Source code</a>
  </div>
  <div class="conatia-card conatia-card-preview">
    <span class="conatia-tag conatia-tag-preview"><i class="fa fa-check-circle"></i> Jakarta Agentic AI TCK</span>
    <h2>Tested on every change</h2>
    <p>Every change to <code>main</code> runs the Jakarta Agentic AI TCK on Eclipse GlassFish 9 with Conatia
      installed, using the deterministic <code>tck</code> model provider.</p>
    <a class="btn btn-conatia" href="{{root}}certifications/"><i class="fa fa-certificate"></i> Compatibility</a>
    <a class="conatia-badge" href="{TCK_RUNS}"><img src="{TCK_BADGE}" alt="TCK status on main"></a>
  </div>
</div>
"""

# ---------------------------------------------------------------- pages

HOME = f"""
{STATUS_CARDS}

<section class="conatia-section">
<div class="conatia-split">
<div>

<h2 id="agentic-ai-for-jakarta-ee">Agentic AI for Jakarta EE</h2>

<p>Eclipse Conatia implements <a href="{SPEC}">Jakarta Agentic AI</a> as a CDI portable extension.
Agents are CDI beans, a CDI event starts a workflow, and language model calls go through the
<code>LargeLanguageModel</code> facade, so you build agents with the APIs you already know.
Conatia adds no runtime libraries beyond what a Jakarta EE runtime provides.</p>

<ul class="fa-ul conatia-checks">
  <li><i class="fa-li fa fa-check"></i>Agents with <code>@Agent</code>, started by a <code>@Trigger</code> event, with
    <code>@Decision</code>, <code>@Action</code> and <code>@OnException</code> phases</li>
  <li><i class="fa-li fa fa-check"></i>One workflow per event, in its own <code>@WorkflowScoped</code> context, with
    interceptors such as <code>@Transactional</code> on every phase</li>
  <li><i class="fa-li fa fa-check"></i><code>{{}}</code> placeholders, JSON Binding conversion and a separate conversation
    per workflow</li>
  <li><i class="fa-li fa fa-check"></i>Built-in providers for Anthropic, OpenAI and Ollama, or your own
    <code>ChatModel</code></li>
  <li><i class="fa-li fa fa-check"></i>Configuration through MicroProfile Config, packaged as an OSGi bundle for
    Eclipse GlassFish</li>
</ul>

<p><a class="btn btn-primary" href="{{root}}documentation/"><i class="fa fa-book"></i> Read the user guide</a></p>

</div>
<div>

{AGENT}

{FIRE}

</div>
</div>
</section>

<section class="conatia-section">
<h2>Choose your model</h2>
<p class="conatia-lead">The <code>LargeLanguageModel</code> facade hands each request to a provider, which you select
  with <code>conatia.llm.provider</code>.</p>
<div class="conatia-tiles">
  <a class="conatia-tile" href="{{root}}documentation/#choosing-a-model">
    <i class="fa fa-comments"></i>
    <h3>Anthropic</h3>
    <p>The Messages API, with <code>anthropic</code></p>
  </a>
  <a class="conatia-tile" href="{{root}}documentation/#choosing-a-model">
    <i class="fa fa-comments"></i>
    <h3>OpenAI</h3>
    <p>Chat Completions, with <code>openai</code></p>
  </a>
  <a class="conatia-tile" href="{{root}}documentation/#choosing-a-model">
    <i class="fa fa-laptop"></i>
    <h3>Ollama</h3>
    <p>Local models, with <code>ollama</code></p>
  </a>
  <a class="conatia-tile conatia-tile-dashed" href="{{root}}documentation/#your-own-model">
    <i class="fa fa-plug"></i>
    <h3>Your own</h3>
    <p>Any model or SDK, as a <code>ChatModel</code> bean</p>
  </a>
</div>
</section>

<section class="conatia-section">
<h2>Explore</h2>
<div class="conatia-tiles">
  <a class="conatia-tile" href="{{root}}downloads/">
    <i class="fa fa-download"></i>
    <h3>Downloads</h3>
    <p>Build Conatia and install it in GlassFish.</p>
  </a>
  <a class="conatia-tile" href="{{root}}documentation/">
    <i class="fa fa-book"></i>
    <h3>Documentation</h3>
    <p>The user guide for Eclipse Conatia 1.0.</p>
  </a>
  <a class="conatia-tile" href="{{root}}certifications/">
    <i class="fa fa-certificate"></i>
    <h3>Compatibility</h3>
    <p>Jakarta Agentic AI TCK results.</p>
  </a>
  <a class="conatia-tile" href="{SOURCE}">
    <i class="fa fa-github"></i>
    <h3>Source code</h3>
    <p>Issues and pull requests on GitHub.</p>
  </a>
</div>
</section>
"""

DOWNLOADS = f"""
<h1 id="downloads">Downloads</h1>

{STATUS_CARDS}

<h2 id="releases">Releases</h2>

<p>Eclipse Conatia has no release yet. Releases will be listed here, with their
<a href="{{root}}certifications/">TCK results</a>, and on <a href="{RELEASES}">GitHub</a>.</p>

<h2 id="snapshot"><i class="fa fa-flask"></i> Build Eclipse Conatia 1.0.0-SNAPSHOT</h2>

<p>Eclipse Conatia 1.0.0 implements Jakarta Agentic AI 1.0. Eclipse GlassFish 9 is the primary runtime.</p>

<div class="conatia-callout">
  <i class="fa fa-exclamation-triangle"></i> Snapshots are for trying out what's coming, not for production.
  Please report what you find in the <a href="{ISSUES}">issue tracker</a>.
</div>

<h3 id="install">1. Install Conatia in GlassFish</h3>

<p>You need JDK 21 or later and Maven. <code>mvn install</code> builds Conatia and runs the TCK on GlassFish. Then copy
two bundles into GlassFish, set one JVM option and restart the server. Conatia goes into <code>glassfish/modules</code>,
the way GlassFish ships Eclipse Krazo. The API goes into <code>glassfish/modules/autostart</code>:</p>

{plain("sh", "git clone " + SOURCE + ".git" + chr(10) + "cd conatia")}

{INSTALL}

<p>The <a href="{{root}}documentation/#installing-in-glassfish">user guide</a> explains why the API goes into
<code>autostart</code> and why the JVM option is needed.</p>

<h3 id="dependency">2. Add the API to your application</h3>

<p>Applications depend on the API with <code>provided</code> scope:</p>

{DEPENDENCY}

<h3 id="model">3. Choose a model</h3>

<p>Select a provider in <code>META-INF/microprofile-config.properties</code>, with system properties or with environment
variables such as <code>CONATIA_LLM_PROVIDER</code>:</p>

{CONFIG}

<p>The <a href="{{root}}documentation/#choosing-a-model">user guide</a> lists the providers and their settings.</p>

<a class="conatia-back-to-top" href="#downloads"><i class="fa fa-arrow-up"></i> Back to top</a>
"""

PROVIDERS = """
<table class="table table-striped">
  <thead>
    <tr><th>Provider</th><th>Endpoint</th><th>Settings (<code>conatia.llm.*</code>)</th></tr>
  </thead>
  <tbody>
    <tr><td><code>anthropic</code></td><td>Anthropic Messages API, <code>anthropic-version: 2026-10-21</code></td>
      <td><code>api-key</code> (or <code>ANTHROPIC_API_KEY</code>), <code>model</code> (default <code>claude-opus-5-5</code>),
        <code>max-tokens</code> (16000), <code>effort</code> (<code>low</code> to <code>max</code>), <code>fallbacks</code>
        (<code>default</code> or <code>none</code>), <code>system</code>, <code>base-url</code>, <code>timeout</code> (seconds)</td></tr>
    <tr><td><code>openai</code></td><td>OpenAI Chat Completions</td>
      <td><code>model</code> (required), <code>api-key</code> (or <code>OPENAI_API_KEY</code>), <code>temperature</code>,
        <code>max-tokens</code>, <code>system</code>, <code>base-url</code>, <code>timeout</code></td></tr>
    <tr><td><code>ollama</code></td><td>Ollama's OpenAI-compatible endpoint, default <code>http://localhost:11434/v1</code></td>
      <td><code>model</code> (required), plus the <code>openai</code> settings</td></tr>
    <tr><td><code>tck</code></td><td>The deterministic model the TCK requires: echo, <code>[tck:fail]</code> and <code>[tck:history]</code></td>
      <td>none</td></tr>
  </tbody>
</table>
"""

DOCUMENTATION = f"""
<h1 id="documentation">Documentation</h1>

<p class="conatia-lead">The user guide for Eclipse Conatia 1.0.0-SNAPSHOT, an implementation of
<a href="{SPEC}">Jakarta Agentic Artificial Intelligence 1.0</a>.</p>

<div class="conatia-toc">
  <strong>Contents</strong>
  <ol>
    <li><a href="#overview">Overview</a></li>
    <li><a href="#writing-an-agent">Writing an agent</a></li>
    <li><a href="#installing-in-glassfish">Installing in GlassFish</a></li>
    <li><a href="#choosing-a-model">Choosing a model</a></li>
    <li><a href="#how-it-works">How it works</a></li>
    <li><a href="#building-and-testing">Building and testing</a></li>
  </ol>
</div>

<h2 id="overview">Overview</h2>

<p>Eclipse Conatia implements Jakarta Agentic AI as a CDI portable extension. It is built entirely on CDI and has no
runtime dependencies beyond what a Jakarta EE server provides. Eclipse GlassFish 9 is the primary runtime.</p>

<table class="table table-striped">
  <thead><tr><th>Module</th><th>Purpose</th></tr></thead>
  <tbody>
    <tr><td><code>conatia-core</code></td><td>The CDI portable extension, workflow engine, <code>@WorkflowScoped</code> context,
      <code>LargeLanguageModel</code> facade and model providers. An OSGi bundle for GlassFish's <code>modules/</code> directory.</td></tr>
    <tr><td><code>conatia-tck</code></td><td>Runs the official Jakarta Agentic AI TCK against GlassFish with Conatia installed.</td></tr>
  </tbody>
</table>

<h2 id="writing-an-agent">Writing an agent</h2>

<p>An agent is a class annotated with <code>@Agent</code>. Its <code>@Trigger</code> method names the event that starts
a workflow, and its phases run in order. A <code>@Decision</code> can stop the workflow; an <code>@Action</code> acts on
the result. Phase parameters receive the triggering event, the most recent earlier result, the
<code>LargeLanguageModel</code> and any other CDI bean.</p>

{AGENT}

<p>Firing the event runs one workflow:</p>

{FIRE}

<h2 id="installing-in-glassfish">Installing in GlassFish</h2>

<p>Copy two bundles into GlassFish, set one JVM option and restart the server. Conatia goes into
<code>glassfish/modules</code>, the way GlassFish ships Eclipse Krazo. The API goes into
<code>glassfish/modules/autostart</code>:</p>

{INSTALL}

<p>The API bundle must be resolved before the first application is deployed. GlassFish decides which classes are beans
from a class model that only sees packages of resolved bundles. If the API bundle isn't resolved yet,
<code>@Agent</code> and <code>@WorkflowScoped</code> aren't recognised in the first deployment after a restart, so agents
without a built-in scope such as <code>@ApplicationScoped</code> are silently not discovered.</p>

<ul>
  <li><strong>The API goes in <code>autostart</code>.</strong> GlassFish resolves bundles in <code>modules</code> lazily,
    but starts the bundles in <code>autostart</code> when the server starts.</li>
  <li><strong>The JVM option is needed too.</strong> GlassFish starts the <code>autostart</code> bundles one at a time,
    in the order the file system lists them, which differs between machines. Felix FileInstall, which is also in
    <code>autostart</code>, holds a lock through its 5 second initial delay. If ConfigAdmin starts after it, the
    start-level thread waits for that lock, so on some machines the API bundle is started only about 5 seconds after
    the server, too late for an application deployed right after startup.
    <code>felix.fileinstall.noInitialDelay=true</code> makes FileInstall scan at once instead of sleeping with the lock
    held.</li>
</ul>

<p>Applications then depend on the API with <code>provided</code> scope:</p>

{DEPENDENCY}

<h2 id="choosing-a-model">Choosing a model</h2>

<p>The <code>LargeLanguageModel</code> facade does everything the specification defines: <code>{{}}</code> placeholder
rendering, JSON Binding conversion, exception mapping and per-workflow conversational state. It hands a rendered request
to an <code>org.eclipse.conatia.spi.ChatModel</code>, which only transports it. The model is chosen on first use:</p>

<ol>
  <li>A CDI bean of type <code>ChatModel</code> in the application, if there is one.</li>
  <li>Otherwise the provider named by <code>conatia.llm.provider</code>.</li>
</ol>

<p>Configuration is read through MicroProfile Config, so it can come from
<code>META-INF/microprofile-config.properties</code>, system properties or environment variables
(<code>CONATIA_LLM_PROVIDER</code>, and so on).</p>

{PROVIDERS}

{CONFIG}

<p>With <code>anthropic</code>, refusal fallbacks (<code>"fallbacks": "default"</code>, beta
<code>server-side-fallback-2026-07-01</code>) are on by default for the models that support them. A refusal that still
stands surfaces as <code>LLMException</code>. Set <code>conatia.llm.fallbacks=none</code> to turn fallbacks off.</p>

<h3 id="your-own-model">Your own model</h3>

<p>The providers use the Jakarta REST client API and JSON-P provided by the server, so they add no libraries. To use any
other model or SDK, implement <code>ChatModel</code> as a CDI bean, or implement <code>ChatModelFactory</code> and
register it with <code>ServiceLoader</code> so that <code>conatia.llm.provider</code> can select it.
<code>LargeLanguageModel.unwrap</code> returns the <code>ChatModel</code>, or whatever the model's own
<code>unwrap</code> exposes, such as an SDK client.</p>

<h2 id="how-it-works">How it works</h2>

<ul>
  <li><strong>Discovery.</strong> <code>@Agent</code> is a stereotype, so agents are discovered in annotated mode. The
    extension introspects each agent class, including inherited phase methods. It reads the class file to get the real
    source declaration order and to tell <code>@Action(order = 0)</code> apart from <code>@Action</code>. Every rule
    the specification makes a deployment error fails deployment: trigger count, outcome count, more than one phase on a
    method, mixed ordering, scope, general observers on <code>@WorkflowScoped</code> agents, and void return types.</li>
  <li><strong>Triggering.</strong> The extension removes <code>@Observes</code> from the trigger and registers its own
    observer for the event type, honouring the parameter's qualifiers, <code>@Priority</code>, transaction phase and
    <code>@ObservesAsync</code>. Each event starts a workflow on the firing thread.</li>
  <li><strong>Workflow context.</strong> Each workflow activates its own <code>@WorkflowScoped</code> context, which
    destroys its instances when the workflow ends, whether it completes, stops at a decision or fails. Workflows nest,
    so an event fired from a phase can start another agent's workflow.</li>
  <li><strong>Phases</strong> are invoked on the agent's contextual reference, so interceptors such as
    <code>@Transactional</code> apply. Parameters resolve in the specification's order: triggering event, most recent
    earlier result, <code>LargeLanguageModel</code>, the exception (in <code>@OnException</code> methods), then CDI.
    Parameters with constraints are validated with Jakarta Validation before the call.</li>
  <li><strong>Errors.</strong> The most specific <code>@OnException</code> method handles a failed phase. If it returns
    normally, the workflow continues with the next step, also when the failure was a parameter failing validation. If
    the handler throws, the exception reaches whoever fired the event. Unchecked exceptions are not wrapped.</li>
</ul>

<h2 id="building-and-testing">Building and testing</h2>

{plain("sh", '''
mvn install                     # core, its tests, and the TCK on GlassFish
mvn -pl conatia-core test       # in-JVM tests on Weld SE only
''')}

<p>The TCK module unpacks GlassFish, copies the API and Conatia bundles into its <code>modules</code> directory, adds
<code>-Dfelix.fileinstall.noInitialDelay=true</code> to the domain, and runs every TCK test through the managed
Arquillian adapter with <code>CONATIA_LLM_PROVIDER=tck</code>. GlassFish 9 needs JDK 21 or later.</p>

<a class="conatia-back-to-top" href="#documentation"><i class="fa fa-arrow-up"></i> Back to top</a>
"""

COMPATIBILITY = f"""
<h1 id="compatibility">Compatibility</h1>

<p>Eclipse Conatia is developed as a compatible implementation of <a href="{SPEC}">Jakarta Agentic AI</a>. Each
certified release will pass the Jakarta Agentic AI Technology Compatibility Kit (TCK). As the
<a href="https://www.eclipse.org/legal/tck.php">Eclipse Foundation TCK License</a> requires, the results will be
published here.</p>

<h2 id="jakarta-agentic-ai-1-0">Jakarta Agentic AI 1.0</h2>

<p>No release of Eclipse Conatia has been certified yet.</p>

<h2 id="continuous-tck">Preview: the TCK on every change</h2>

<p>Every change to the <code>main</code> branch runs the Jakarta Agentic AI TCK, which is still in development, on
Eclipse GlassFish with Conatia installed. These runs are not a certification.</p>

<table class="table table-striped conatia-compat-table">
  <thead>
    <tr><th>Conatia</th><th>Runtime</th><th>Java</th><th>Model provider</th><th>Result</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>1.0.0-SNAPSHOT</td>
      <td>Eclipse GlassFish 9.0.0-M4</td>
      <td>Java 21 or later</td>
      <td><code>tck</code></td>
      <td><a href="{TCK_RUNS}"><img src="{TCK_BADGE}" alt="TCK status on main"></a></td>
    </tr>
  </tbody>
</table>

<p>The <a href="{{root}}documentation/#building-and-testing">user guide</a> describes how to run the TCK yourself.</p>
"""

def write(path, content):
    target = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)

write("index.html", page("index.html", "home", TITLE, HOME, hero=True))
write("downloads/index.html", page("downloads/index.html", "downloads", "Downloads", DOWNLOADS))
write("documentation/index.html", page("documentation/index.html", "documentation", "Documentation", DOCUMENTATION))
write("certifications/index.html", page("certifications/index.html", "compatibility", "Compatibility", COMPATIBILITY))
print(f"Wrote 4 pages to {OUT}")
