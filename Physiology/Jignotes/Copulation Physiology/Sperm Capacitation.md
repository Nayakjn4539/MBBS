---
status: pending
tags: []
subject: Physiology
topic: Copulation Physiology
up: 1058
---

# Sperm Capacitation

**Definition and Overview**
Capacitation is the final, essential maturation process that spermatozoa undergo after being ejaculated into the female genital tract. This physiological transformation prepares the sperm to successfully penetrate and fertilize the ovum. 

*   **Location:** Primarily occurs in the [[uterus]] and the [[fallopian tubes]] (oviducts).
*   **Significance:** Without capacitation, naturally ejaculated sperm cannot undergo the [[acrosomal reaction]] or fertilize an egg *in vivo*. However, note that in vitro fertilization (IVF) can still occur, as specific culture media can artificially induce these changes.

---

### **Mechanism and Steps of Capacitation**

When spermatozoa leave the male genital ducts and enter the female tract, a series of structural and biochemical changes are triggered:

1.  **Washing Away of Inhibitory Factors:** 
    Fluids within the uterus and fallopian tubes wash away multiple inhibitory factors (originating from [[seminal fluid]]) that previously suppressed sperm activity and prevented premature enzyme release.
2.  **Cholesterol Depletion:**
    While stored in the male tract, the sperm acrosome is heavily coated with [[cholesterol]], making the membrane rigid and tough. As sperm swim upward in the uterine cavity, this cholesterol is rapidly depleted. The removal of cholesterol significantly weakens the acrosome membrane at the head of the sperm.
3.  **cAMP-Mediated Calcium Influx:**
    The weakened membrane becomes highly permeable to calcium ions. Mediated by [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]), a massive calcium influx occurs across the sperm membrane.
4.  **Hyperactivation of Sperm Motility:**
    The surge of intracellular [[calcium]] powerfully alters the beating pattern of the flagellum. The sperm transitions from a steady wave-like motion to a highly vigorous, whip-like, thrashing movement (hyperactivation), providing the thrust needed to push through the protective layers of the ovum.
5.  **Preparation for the Acrosomal Reaction:**
    The influx of calcium and the weakened membrane fully prime the acrosome to rapidly release its proteolytic enzymes (such as hyaluronidase and acrosin) the moment the sperm contacts the granulosa cell mass and the zona pellucida of the egg.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential steps of sperm capacitation from the washing of seminal fluids and cholesterol depletion to calcium influx and hyperactive motility

---

### **Male Tract vs. Female Tract Sperm Status**

| Feature | Sperm in Male Genital Tract (Decapacitated) | Sperm in Female Genital Tract (Capacitated) |
| :--- | :--- | :--- |
| **Inhibitory Factors** | Present (keeps sperm dormant) | Washed away by female secretions |
| **Membrane Cholesterol** | High (rigid, stabilizes acrosome) | Low (membrane becomes fluid and weak) |
| **Intracellular Calcium** | Low | High (massive influx) |
| **Motility Pattern** | Weakly motile / progressive | Hyperactivated / vigorous thrashing |
| **Fertilizing Capacity** | Incapable of fertilization | Fully capable of fertilization |

---

### **Clinical and Applied Aspects**

*   **Decapacitation:** In the epididymis and through [[seminal vesicle]] secretions, sperm undergo "decapacitation." This is a protective mechanism to prevent the spermatozoa from undergoing the acrosomal reaction prematurely before making contact with the ovum. 
*   **Infertility & IVF:** If male sperm fail to capacitate naturally, or if the female genital tract environment is hostile (e.g., highly acidic or lacking proper fluids), it can result in infertility. In in vitro fertilization, sperm are washed and incubated in specialized media that mimic female tract fluids to artificially induce capacitation and prepare them for fertilization.

---

### **Memory Aid**

**Mnemonic to remember the steps of Capacitation:** **WICCA** (Sperm uses *WICCA* magic to fertilize the egg!)
*   **W** - **W**ash away inhibitory factors
*   **I** - **I**nflux of calcium
*   **C** - **C**holesterol loss (membrane weakens)
*   **C** - **c**AMP mediated hypermotility
*   **A** - **A**crosomal reaction preparation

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
