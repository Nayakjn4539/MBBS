---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 14
---
# Fertilization
### Fertilization and Early Embryonic Development
Fertilization marks the beginning of the embryonic period and involves a complex sequence of events culminating in the fusion of male and female gametes to form a diploid zygote. 

**Site of Fertilization:** The most common site for this process is the ampulla of the fallopian tube.

#### Events Prior to Fertilization
Before a sperm can successfully fertilize an ovum, it must undergo specific physiological changes within the female reproductive tract. 
*   **Capacitation**: This is the mandatory process by which sperms become capable of fertilizing the ova.
    *   **Time Required:** It takes approximately 6 to 8 hours to complete.
    *   **Site:** The process begins at the cervix, but the main site of capacitation is the fallopian tube. 
    *   **Physiological Change:** During this phase, the sperms become hypermotile, allowing them to forcefully propel toward the ovum.
    *   **In-vitro Application:** In assisted reproductive techniques, in vitro capacitation typically takes about 2 hours.

> [!warning] Diagram Alert
> flowchart showing the journey of sperm from the cervix to the fallopian tube, highlighting the physiological changes of capacitation and hypermotility
```mermaid
graph TD
    A["Sperm Deposition at the Cervix"] --> B["Passage Through Cervical Canal"]

    B --> B1["Traversing alkaline cervical mucus"]
    B --> B2["Guided by estrogen-induced microchannels & spinnbarkeit"]

    B --> C["Ascent Through Uterine Cavity"]

    C --> C1["Propelled by uterine myometrial contractions"]
    C --> C2["Rapid transport toward cornual tubal ostia"]

    C --> D["Arrival at Fallopian Tube (Isthmus)"]

    D --> E["Physiological Capacitation (2–6 Hours)"]

    E --> E1["Removal of acrosomal glycoproteins & cholesterol"]
    E --> E2["Ca2+ influx, H+ efflux & ↑ intracellular pH"]
    E --> E3["Activation of cAMP-dependent protein phosphorylation"]

    E --> F["Induction of Sperm Hypermotility"]

    F --> F1["Shift to high-amplitude, whiplash flagellar movement"]
    F --> F2["Provides mechanical thrust to navigate tubal lumen"]

    F --> G["Ascent to Ampulla & Binding to Zona Pellucida (ZP3)"]

    G --> H["Acrosome Reaction"]

    H --> H1["Fusion of outer acrosomal & sperm plasma membranes"]
    H --> H2["Release of hyaluronidase & acrosin enzymes"]

    H --> I["Zona Pellucida Penetration & Fusion with Oolema"]
```
#### The Process of Fertilization
*   **Sperm Binding:** Once hypermotile, the sperms bind to the zona pellucida, an acellular glycoprotein layer surrounding the oocyte. The primary receptor for the sperm on the zona pellucida is **ZP3**.
*   **Zona Reaction**: Following the penetration of the first sperm, the zona pellucida undergoes a structural and chemical change. It becomes impermeable to any other sperms, a critical defense mechanism that prevents polyspermy (fertilization by more than one sperm).

*Mnemonic for Early Development Stages:*
**Z**ebras **M**ake **B**ig **I**mpressions 
(**Z**ygote $\rightarrow$ **M**orula $\rightarrow$ **B**lastocyst $\rightarrow$ **I**mplantation)

#### Post-Fertilization Cleavage and Transport
Following successful fertilization, the zygote travels down the fallopian tube toward the uterine cavity, undergoing a series of rapid mitotic divisions known as cleavage.
*   **Division Sequence:** Zygote $\rightarrow$ 2-cell stage $\rightarrow$ 4-cell stage $\rightarrow$ 8-cell stage $\rightarrow$ 16-cell stage (known as the [[Morula]]) $\rightarrow$ [[Blastocyst]].
*   The morula remains surrounded by the zona pellucida as it divides and travels.

> [!warning] Diagram Alert
> illustration of the sequence of zygote cleavage from the 2-cell stage through the morula and blastocyst stages, showing the eventual hatching from the zona pellucida

#### Timeline of Important Events Following Fertilization

The chronological progression of the embryo from the moment of fertilization to [[implantation]] is highly predictable.

| Time Post-Fertilization | Embryonic Stage / Event |
| :--- | :--- |
| **'0' hour** | **Fertilization** (typically occurs on day 14–15 from the LMP) |
| **30 hours** | 2-cell stage (formation of early blastomeres) |
| **40–50 hours** | 4-cell stage |
| **72 hours** | 12-cell stage |
| **96 hours (Day 3–4)** | 16-cell stage (**Morula**). The morula enters the uterine cavity |
| **4th–5th day** | The zona pellucida disappears (a process often referred to as "hatching") |
| **5th day** | **Blastocyst** formation is complete |
| **5th–6th day** | Blastocyst begins attachment to the endometrial surface (**Implantation**) |
| **6th–7th day** | Differentiation of the [[trophoblast]] into cytotrophoblast and syncytiotrophoblast layers |
| **10th day** | Synthesis of hCG by the syncytiotrophoblast begins |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
