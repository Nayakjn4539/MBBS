---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 575
---

# Acute Gastritis

### Definition
Acute gastritis is an acute, transient inflammation of the gastric mucosa predominantly characterized by the infiltration of [[Leukocyte Classification#Neutrophils|neutrophils]]. It occurs as a result of acidic damage to the stomach mucosa when there is a fundamental imbalance between the protective mucosal defenses and the harsh acidic environment of the stomach.

### Aetiology and Risk Factors
Various local and systemic factors disrupt the gastric mucosal barrier, leading to acute inflammation. 

**Mnemonic to remember causes of Acute Gastritis: "STOMACH"**
*   **S**tress (severe emotional or physical stress)
*   **T**rauma (Burns, CNS injury, Surgery)
*   **O**ral Drugs (NSAIDs, Aspirin, Corticosteroids)
*   **M**icrobes (*H. pylori*, viruses)
*   **A**lcohol (heavy consumption)
*   **C**hemicals (corrosives)
*   **H**ypoperfusion (Ischemia/Shock)

The specific aetiological agents include:
1. **Drugs and Medications**: Intake of non-steroidal anti-inflammatory drugs (NSAIDs), [[aspirin]], cortisone, phenylbutazone, [[indomethacin]], iron preparations, and various chemotherapeutic agents. *Pathological insight: NSAIDs decrease the production of prostaglandin E2 (PGE2), which normally protects the gastric mucosa*.
2. **Severe Stress**: Extreme physiological or emotional stress, including shock, severe trauma, anger, resentment, and major surgeries. 
3. **Specific Stress Ulcers**:
   *   **Curling ulcer**: Arises following severe burns. The extensive fluid loss causes hypovolemia, which leads to decreased [[Waldeyer's ring#Blood Supply|blood supply]] and subsequent gastric ischemia.
   *   **Cushing ulcer**: Occurs secondary to increased intracranial pressure (CNS trauma/tumours). This directly stimulates the vagus nerve, leading to massive hypersecretion of gastric acid.
4. **Infections**: [[Helicobacter pylori]] (H. pylori) is a common bacterial cause. Other infectious agents include viruses (e.g., [[Acute viral Hepatitis|viral hepatitis]], [[influenza]], [[infectious mononucleosis]]), fungi, and parasites.
5. **Chemical and Physical Agents**: Ingestion of corrosive chemicals (such as caustic soda, phenol, lysol), heavy alcohol consumption, gastric irradiation, and freezing can directly induce mucosal necrosis.

### Pathogenesis
> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of acute gastritis, illustrating the imbalance between protective mucosal factors (mucin, bicarbonate, blood flow) and aggressive forces (gastric acid, NSAIDs, H. pylori)

The normal gastric mucosa is protected by a robust defense system comprising a thick mucin layer (produced by foveolar cells), continuous bicarbonate secretion by the surface epithelium, and an intact mucosal blood supply that provides nutrients and clears leaked acid. Acute gastritis develops when this defense is compromised via three main mechanisms:
*   **Reduced Blood Flow**: Conditions like shock or severe burns cause mucosal hypoperfusion due to [[Acute Limb ischemia|ischemia]], impairing the clearance of damaging acid and starving the tissue of oxygen.
*   **Acid Hypersecretion**: Increased gastric acid secretion and its subsequent accumulation overwhelm and destroy the epithelial barrier.
*   **Buffer Depletion**: Decreased production of the [[bicarbonate buffer]] leaves the surface epithelium vulnerable to direct proteolytic digestion and acid burns.

### Morphology

| Feature | Description |
| :--- | :--- |
| **Gross Pathology** | The gastric mucosa appears heavily edematous, hyperemic, and coated with abundant mucus. Distinct hemorrhagic spots (petechiae) are scattered across the surface. In severe forms, termed acute hemorrhagic or erosive gastritis, the superficial mucosa is sloughed off entirely, exposing raw, bleeding tissue beds. |
| **Microscopic Pathology** | The lamina propria shows variable degrees of [[edema]] and dense infiltration by neutrophils. The acid-induced damage spans a spectrum: it may manifest as simple superficial inflammation, progress to [[Secondary Skin Lesions#Erosion\|erosion]] (defined as the focal loss of the superficial epithelium), or deepen into a frank gastric ulcer (characterized by the complete loss of the mucosal layer). |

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
