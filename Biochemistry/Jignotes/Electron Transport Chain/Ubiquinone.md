---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 266
---

# Ubiquinone

### **Overview of Ubiquinone (Coenzyme Q)**

Ubiquinone, widely known as [[Coenzyme Q]] or CoQ10, is a vital, lipid-soluble mobile electron carrier within the Electron Transport Chain (ETC) located in the [[ATP Synthase|inner mitochondrial membrane]]. Its name derives from its ubiquitous presence in virtually all living biological systems. It plays a central role in oxidative phosphorylation by shuttling reducing equivalents between enzyme complexes.

> [!warning] Diagram Alert
> Flowchart demonstrating the structural reduction of Ubiquinone (Q) to Semiquinone (QH) and finally to the fully reduced Ubiquinol (QH2) state

### **Chemical Structure and Properties**

*   **Core Structure:** It is a quinone derivative attached to a long, variable isoprenoid side chain.
*   **Species Variation:** The chain length of the isoprenoid tail varies among species. Mammalian tissues exclusively possess a quinone with 10 isoprene units, hence the specific designation [[Coenzyme Q10]] or CoQ10.
*   **Functional Partitioning:** 
    *   **The Quinone Ring:** This is the active portion of the molecule that actually undergoes reversible oxidation-reduction reactions.
    *   **The Isoprenoid Tail:** This highly hydrophobic chain remains unchanged during electron transfer. Its sole function is to make the molecule highly lipid-soluble, allowing it to freely and rapidly diffuse laterally through the semifluid lipid bilayer of the inner mitochondrial membrane.

### **Mechanism of Action in the Electron Transport Chain**

Ubiquinone acts as a central collection point for electrons derived from various metabolic fuels, functioning as a bridge between the initial dehydrogenase complexes and the later cytochrome complexes.

#### **1. Electron Acceptance**
Ubiquinone collects electrons from multiple sources:
*   It accepts a pair of electrons from [[NADH]] via [[Complex I]] (NADH-CoQ reductase).
*   It accepts a pair of electrons from FADH2 via [[Complex II]] (Succinate-CoQ reductase).

#### **2. The Three Oxidation States**
Unlike many other carriers that can only accept one electron at a time, Ubiquinone has the unique ability to accept either one or two electrons (along with corresponding protons). It is reduced successively in a stepwise manner:

| State | Chemical Name | Symbol | Description |
| :--- | :--- | :--- | :--- |
| **Fully Oxidized** | Ubiquinone | Q | Has not accepted any electrons or protons. |
| **Intermediate** | Semiquinone | QH• | Has accepted exactly 1 electron and 1 proton (a free radical intermediate). |
| **Fully Reduced** | Ubiquinol / Quinol | QH2 | Has accepted 2 electrons and 2 protons. |

#### **3. Electron Donation and the Q Cycle**
*   Once fully reduced to Ubiquinol (QH2), the molecule diffuses through the membrane to deliver its electrons to [[Complex III]] (CoQ-cytochrome c reductase).
*   At Complex III, it participates in the **Q cycle**. This cycle is crucial because it facilitates the thermodynamic switching from a two-electron carrier (Ubiquinol) to a single-electron carrier ([[Cytochrome c]]). 
*   In the process, two molecules of Cytochrome c are reduced for every molecule of Ubiquinol oxidized.

### **Clinical and Pharmacological Significance**

*   **Statin Therapy Link:** [[Cholesterol]] and Ubiquinone share a common early biosynthetic pathway (both utilize isoprene units synthesized via [[HMG-CoA reductase]]). Medications like [[HMG-CoA Reductase Inhibitors|Statins]], which inhibit HMG-CoA reductase to lower cholesterol, can inadvertently decrease the body's endogenous production of Coenzyme Q10. This is why some physicians recommend CoQ10 supplementation to patients on statin therapy to prevent muscle weakness and mitochondrial dysfunction.
*   **Antioxidant Properties:** Aside from its role in ATP generation, the reduced form (Ubiquinol) acts as a powerful lipophilic antioxidant, protecting membrane [[phospholipids]] and [[mitochondrial DNA]] from [[lipid peroxidation]] and damage caused by [[reactive oxygen species]] (ROS).

***

**Mnemonic to Remember CoQ's Role:**
Think of **CoQ** as the **"Quick Courier"** 
It **Quickly** carries electrons from **I and II** and delivers them to **III**, freely driving through the lipid membrane traffic!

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
