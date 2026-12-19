---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 634
---

# Duodenal Ulcer

#### Definition and Location
A duodenal ulcer is a type of [[Peptic Ulcer Disease\|peptic ulcer]] that forms in the mucosal lining of the [[Parts of GI System|duodenum]]. It most frequently occurs in the proximal segment, usually just above the ampulla of Vater, because the highly acidic chyme entering from the stomach has not yet been neutralized by alkaline [[pancreatic juice]] in this region.

> [!warning] Diagram Alert
> anatomical diagram showing the stomach and duodenum highlighting the typical locations of duodenal ulcers above the ampulla of vater

#### Pathophysiology and Causes
A duodenal ulcer develops fundamentally due to an imbalance between the aggressive factors (rate of gastric juice secretion) and defensive factors (the gastroduodenal mucosal barrier and neutralization by duodenal juices). 

*   **[[Helicobacter pylori]] Infection:** This is the most common cause. *H. pylori* is a Gram-negative bacillus that secretes urease, an enzyme that converts urea into carbon dioxide and [[ammonia]]. The ammonia buffers the acid, creating a microenvironment that allows the bacteria to survive. 
    *   *H. pylori* colonizes the antral mucosa, causing inflammation and inhibiting the secretion of [[somatostatin]] from D cells.
    *   Decreased somatostatin removes the inhibitory brake on G cells, facilitating continuous [[gastrin]] release. 
    *   This leads to elevated serum gastrin levels and marked hypersecretion of [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]].
*   **Nonsteroidal anti-inflammatory drugs (NSAIDs):** Routine use inhibits the production of [[prostaglandins]], which subsequently decreases the secretion of protective mucus and bicarbonate, allowing autodigestion of the mucosa.
*   **[[Zollinger-Ellison syndrome]]:** A condition caused by a non-α, non-β gastrin-secreting tumor (gastrinoma) located predominantly in the [[pancreas]]. The massive release of gastrin causes severe, protracted hypersecretion of gastric acid.

#### Clinical Features
*   **Epigastric pain:** The cardinal symptom is upper abdominal pain.
*   **Timing of Pain:** Typically experienced on an empty stomach and is characteristically relieved by the intake of food, water, or antacids.
*   **Complications:** If the disease is left untreated, it can lead to severe clinical manifestations:
    *   [[Hematemesis]] (vomiting of blood).
    *   Malena (dark, tarry stool indicative of upper gastrointestinal bleeding).
    *   Vomiting secondary to pyloric obstruction.
    *   [[Peritonitis]] resulting from ulcer perforation into the peritoneal cavity.

> **Mnemonic for Duodenal Ulcer Complications:**
> Remember **HOP** for a worsening ulcer!
> **H**emorrhage (Hematemesis / Malena)
> **O**bstruction (pyloric obstruction)
> **P**erforation (Peritonitis)

#### Diagnosis
| Diagnostic Modality | Clinical Significance |
| :--- | :--- |
| **[[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy\|Endoscopy]] (Gastroscopy)** | Allows direct visualization of the duodenal lumen and exact localization of the ulcer. |
| **Biopsy & Culture** | Tissue sample is collected to rule out malignancy and cultured to confirm the presence of Helicobacter pylori. |
| **[[Biochemical Tests for bacterial Identification#Urease Test\|Urease test]]** | Rapid test performed on the biopsy sample to detect *H. pylori* urease activity. |
| **Serum gastrin Levels** | Moderately elevated in *H. pylori* infections; massively elevated in Zollinger-Ellison syndrome. |
| **Barium-Meal X-Ray** | Outlines the contour of the upper small intestine and delineates the location/size of the ulcer. |

#### Management and Treatment
**Medical Therapy**
The primary goal is to eradicate the underlying cause, reduce acid secretion, and coat the ulcerated tissue.
1.  **Proton-pump inhibitors (PPIs):** Drugs like [[omeprazole]] inhibit the H+-K+ ATPase (proton pump) on the [[parietal cells]], blocking the final step of gastric acid secretion. This is the most effective pharmacologic treatment.
2.  **H2 receptor blockers:** Antagonize the action of [[histamine]] on parietal cells to reduce acid secretion.
3.  **Antibiotics:** High-dose antibiotics (e.g., [[amoxicillin]]) are prescribed to eradicate Helicobacter pylori.
4.  **Mucosal Protectants:** [[Sucralfate]] (a sucrose octasulfate) provides a physical protective layer over the ulcer, promoting mucosal healing.
5.  **Antacids:** Provide immediate, temporary relief from epigastric pain by neutralizing existing luminal acid.

**Surgical Therapy**
Surgery is reserved for intractable pain, frequent recurrence, or severe complications (perforation/obstruction).
*   **Vagotomy:** Severing the branches of the vagus nerve (truncal, selective, or highly selective) to eliminate parasympathetic stimulation of gastric acid secretion.
*   **Drainage Procedures:** Because vagotomy causes gastric stasis, it is often paired with a drainage procedure like pyloroplasty or gastrojejunostomy (Billroth II) to ensure proper emptying of chyme into the duodenum.
*   **Antrectomy:** Partial removal of the gastric antrum to eliminate the primary source of gastrin (the G cells).

> [!warning] Diagram Alert
> flowchart showing the stepwise management of duodenal ulcers from medical management with PPIs and antibiotics to surgical options like vagotomy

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
