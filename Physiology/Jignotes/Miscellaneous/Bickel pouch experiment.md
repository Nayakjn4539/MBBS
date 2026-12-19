---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1517
---

# Bickel pouch experiment

### Experimental Gastric Pouches: The Bickel Pouch

*Clinical Note: While the provided literature identifies the existence of various experimental pouches for studying gastric secretion, the specific anatomical definitions of the Bickel, Pavlov, Farrell, and Ivy pouches detailed below are supplemented from external medical literature for your independent verification.*

In gastrointestinal physiology, experimental pouches are surgically created isolated compartments of the stomach used to study the mechanisms and regulation of gastric secretion. They help physiologists differentiate between the **neural** and **hormonal (humoral)** control of gastric acid production during the cephalic phase, gastric phase, and intestinal phase.

> [!warning] Diagram Alert
> Illustration showing the stomach with surgically isolated pouches, differentiating the innervated Pavlov pouch from the denervated Heidenhain and Bickel pouches

### The Bickel Pouch
*   **Definition:** The Bickel pouch is an entirely **denervated gastric pouch**.
*   **Nerve Supply:** Both the parasympathetic innervation (vagus nerve) and the sympathetic nerve supplies are completely severed. 
*   **Physiological Significance:**
    *   Because it lacks all autonomic innervation, any gastric acid secretion observed in a Bickel pouch must be entirely due to **blood-borne humoral factors** (such as circulating [[gastrin]] or [[histamine]]).
    *   It successfully demonstrates that gastric secretion can occur independently of central nervous system input.

### Comparison of Experimental Gastric Pouches
The differences in surgical preparation determine which physiological mechanism is being isolated during testing.

| Type of Pouch | Innervation Status | Primary Physiological Use |
| :--- | :--- | :--- |
| **Pavlov pouch** | **Fully Innervated** (Vagal & Sympathetic intact) | Studies normal physiological gastric secretion including both neural and hormonal phases. |
| **Heidenhain pouch** | **Vagally Denervated** (Sympathetic intact) | Helps study the influence of neural factors versus humoral factors on gastric secretion. |
| **Bickel pouch** | **Totally Denervated** (Vagal & Sympathetic cut) | Proves the exclusive role of blood-borne humoral factors (e.g., gastrin). |
| **Farrell pouch** / **Ivy pouch** | **Transplanted Pouch** (Moved to subcutaneous tissue/mammary gland) | Absolutely denervated with a completely new blood supply. Demonstrates pure humoral control. |

**Mnemonic to remember pouch innervation:**
*   **P**avlov = **P**arasympathetic intact.
*   **H**eidenhain = **H**alf innervated (Vagus cut, Sympathetic intact).
*   **B**ickel = **B**oth cut (Totally denervated).

### Related Gastric Secretion Experiments
To thoroughly study the different phases of gastric secretion, other classical experiments are performed alongside pouch studies:

#### Sham Feeding Experiment
*   **Objective:** To study the neural control of the cephalic phase of gastric secretion.
*   **Procedure:**
    *   An animal is surgically prepared with a neck fistula (esophageal fistula).
    *   Food is chewed and swallowed but drops out through the fistula, meaning **food is not allowed to enter into the stomach**.
    *   At the same time, gastric juice is collected directly from the stomach through a gastric cannula during the process of eating.
*   **Findings:** The simple acts of smelling, seeing, and chewing food stimulate significant hydrochloric acid secretion mediated by the vagus nerve, confirming the existence of the cephalic phase.

#### Autoregulation of Gastric Acid Secretion
*   When the chyme bathing the gastric mucosa becomes highly acidic (pH < 2), it effectively reduces further HCl secretion.
*   This is called **autoregulation of gastric acid secretion**, where the profound acidity inhibits both the G cells (reducing gastrin release) and the [[parietal cells]] directly.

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
