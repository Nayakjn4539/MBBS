---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 538
---

# Aspiration Pneumonia

**Aspiration pneumonia** is a severe form of pulmonary infection that develops when gastric contents, food, saliva, or nasopharyngeal secretions are inhaled into the lower respiratory tract. 

#### Risk Factors and Pathogenesis
The primary mechanism involves the failure of the normal gag and swallow reflexes, allowing non-sterile oropharyngeal contents to enter the lungs. 

1. **Altered Sensorium:** Patients with a depressed cough reflex or altered states of consciousness are at the highest risk. 
2. **Classic Patient Demographics:** It is most characteristically seen in alcoholics and comatose patients. 
3. **Infectious Inoculum:** The aspirated material is typically non-sterile and carries a heavy load of bacterial flora from the upper airways.

**Mnemonic for Risk Factors:**
> **ABC** of Aspiration Risk:
> **A**lcoholics
> **B**rain injury/Altered sensorium (Comatose)
> **C**ough reflex severely depressed

#### Causative Organisms
Unlike typical community-acquired pneumonias, aspiration pneumonia is predominantly a polymicrobial infection heavily driven by anaerobic bacteria originating from the [[oropharynx]].

| Bacterial Classification | Key Organisms | 
| :--- | :--- | 
| **Anaerobes** (Most common) | *Bacteroides* |
| | *Fusobacterium* |
| | *Peptococcus* |

**Mnemonic for Anaerobic Bugs:**
> **FBP** (Think: **F**oul **B**reathing **P**atients)
> **F**usobacterium
> **B**acteroides
> **P**eptococcus

#### Morphological and Histopathological Features
The introduction of acidic, particulate, and bacteria-laden aspirate induces a massive inflammatory response in the pulmonary parenchyma.

* **Gross Pathology:**
  * Causes widespread bronchopneumonia affecting the dependent portions of the lungs.
  * Displays multiple areas of extensive [[Tissue Necrosis|necrosis]] and suppuration.
* **Microscopic Pathology:**
  * Dense acute inflammatory exudates predominantly filling the alveolar spaces.
  * **Special Feature:** If the aspirate contains food particles, a characteristic granulomatous reaction can be observed. 
  * This reaction typically features foreign body giant cells surrounding the aspirated vegetable matter or food debris.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of aspiration pneumonia starting from an altered sensorium to the inhalation of oropharyngeal anaerobes, leading to widespread bronchopneumonia, granuloma formation around food particles, and eventual lung abscess development

#### Complications and Sequelae
Because the anaerobic infection is highly destructive, the clinical course is often complicated by severe structural damage to the lung tissue.
* **[[Lung Abscess]]:** Aspiration pneumonia is a major cause of primary lung abscess formation. The tissue destruction and suppuration coalesce to form pus-filled cavities.
* **Pulmonary Cavities:** The ongoing necrosis leads to the formation of large pulmonary cavities (honeycomb lung appearance in chronic stages).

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
