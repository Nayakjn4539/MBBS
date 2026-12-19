---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 925
---

# Pancreatic Polypeptide

### **Pancreatic Polypeptide (PP)**

**Pancreatic polypeptide** is a hormone produced by the **endocrine pancreas** that plays a regulatory role in gastrointestinal function and nutrient absorption. 

#### **Source and Biochemistry**
*   **Source:** Secreted predominantly by the **[[F cells]]** (also known as **PP cells**) of the **[[Islets of Langerhans]]**. These cells constitute approximately 1% to 2% of the total islet cell mass and are mostly located in the posterior part of the head of the **[[pancreas]]** (derived from the ventral pancreatic bud).
*   **Structure:** It is a linear **polypeptide hormone** consisting of 36 **amino acid residues**.
*   **Polypeptide Family:** It is structurally related to two other 36-amino acid peptides: **Polypeptide YY** (a gastrointestinal peptide) and **Neuropeptide Y** (found in the brain and **[[autonomic nervous system]]**). All three peptides characteristically end in a **[[tyrosine]]** residue and are amidated at their carboxyl terminal.

#### **Regulation of Secretion**
The secretion of **pancreatic polypeptide** is highly dependent on vagal (**cholinergic control**) input to the pancreas. Administration of **[[atropine]]** (an anticholinergic drug) significantly decreases its plasma levels. 

| **Stimulators of PP Secretion** | **Inhibitors of PP Secretion** |
| :--- | :--- |
| **Protein-rich meals** (indirect stimulation, as isolated IV amino acids do not stimulate release) | **[[Somatostatin]]** |
| **Fasting** | Intravenous **[[glucose]]** |
| **Exercise** | **Atropine** (blocks cholinergic pathways) |
| Acute **[[Hypoglycemia in neonate\|hypoglycemia]]** | |

> **Mnemonic for Stimulators of PP Secretion:**
> Remember **PEPH** 
> **P**rotein meal
> **E**xercise
> **P**rolonged Fasting
> **H**ypoglycemia

#### **Physiological Actions**
While its exact standalone physiological necessity is still heavily researched, the observed actions of **pancreatic polypeptide** include:
*   **Gastrointestinal Regulation:** It slows the absorption of food in the **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]**.
*   **Nutrient Buffering:** By slowing down absorption, it helps "smooth out" the peaks and valleys of nutrient uptake following a meal, ensuring a more steady delivery of nutrients into the bloodstream.

> [!warning] Diagram Alert
> Flowchart illustrating the vagal/cholinergic stimulation of F cells leading to Pancreatic Polypeptide release and its subsequent inhibitory effects on GI food absorption

#### **Clinical & Applied Aspects**
*   **Tumor Marker**: Increased secretion of **pancreatic polypeptide** is invariably associated with **islet cell tumors**. Because of this, elevated baseline plasma levels of this hormone serve as an excellent clinical **tumor marker** for identifying non-functioning or mixed **endocrine tumors** of the pancreas.
*   **Indicator of Autonomic Neuropathy**: Because the release of PP in response to **hypoglycemia** is vagally mediated, a failure of plasma PP concentration to rise during a hypoglycemic challenge suggests a loss of **cholinergic innervation** to the pancreatic islets. This can be used as a clinical test to diagnose **diabetic autonomic neuropathy** or other vagal nerve defects.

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
