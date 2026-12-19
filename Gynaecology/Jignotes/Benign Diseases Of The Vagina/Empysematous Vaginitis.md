---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vagina
up: 217
---
# Empysematous Vaginitis

*(Note: The specific condition "Emphysematous Vaginitis" is not explicitly detailed in the provided source excerpts. The following notes are derived from general medical expertise to ensure a complete answer for the student, with references to the causative agents found in the sources.)*

### **Emphysematous Vaginitis (Vaginitis Emphysematosa)**

Emphysematous Vaginitis is a rare, benign, and self-limiting condition of the vagina and ectocervix characterized by the presence of multiple gas-filled cysts in the submucosal tissue.

#### **Etiology and Associations**
The exact etiology is not fully understood, but it is strongly associated with infectious and immunosuppressed states.
*   **Infections:** It is most commonly associated with [[Trichomonas vaginalis]] and [[Bacterial Vaginosis]] (Gardnerella vaginalis).
*   **Pregnancy:** Hormonal changes and immunosuppression during pregnancy may predispose women to this condition.
*   **Immunosuppression:** Seen in patients with renal transplants or those on immunosuppressive therapy.
*   **Others:** Congestive heart failure, pulmonary diseases (rare associations).

#### **Pathophysiology**
*   **Mechanism:** The gas-filled cysts are believed to be formed by gas-producing bacteria (like *Trichomonas* or *Gardnerella*) fermenting glucose within the tissues.
*   **Gas Composition:** The gas within the cysts is primarily **Carbon Dioxide (CO2)**, not air.
*   **Histology:**
    *   Cystic spaces located in the Lamina Propria.
    *   Lined by **multinucleated giant cells** (foreign body giant cells) and macrophages.
    *   Hyperplasia of the overlying epithelium.

#### **Clinical Features**
The condition is often asymptomatic and discovered incidentally during a routine pelvic examination. When symptomatic, features include:
*   **Discharge:** Profuse vaginal discharge (often due to the underlying Vaginitis like Trichomoniasis or Bacterial Vaginosis).
*   **Pruritus:** Itching and irritation of the vulva and vagina.
*   **Sensation:** Rarely, a patient may report a "popping" sensation.
*   **Pain:** Dyspareunia (painful intercourse) or lower abdominal dull ache.

#### **Diagnosis**
**1. Speculum Examination**
*   **Appearance:** Multiple, small (1–2 mm), tense, cystic nodules on the vaginal mucosa and ectocervix.
*   **Color:** The cysts appear greyish or bluish.
*   **Inflammation:** The surrounding vaginal mucosa is often red, inflamed, and hyperemic ("Strawberry" appearance if Trichomonas is the cause).

**2. Palpation (Digital Examination)**
*   **Crepitus:** The hallmark sign is a characteristic **"crackling"** or **crepitus** sensation on palpation as the gas cysts rupture.
*   **Sound:** A distinct **"popping" sound** may be audible when cysts rupture.

**3. Imaging and Tests**
*   **Wet Mount/Saline Microscopy:** To identify the causative organism (e.g., motile flagellated pear-shaped organisms for *Trichomonas* or Clue Cells for *Bacterial Vaginosis*).
*   **Biopsy:** Usually not required but confirms diagnosis if carcinoma is suspected. Shows gas-filled spaces with giant cells.
*   **Radiology (CT/MRI):** Shows air pockets in the vaginal wall (rarely needed).

> > [!warning] Diagram Alert
> Schematic drawing of the vagina on speculum exam showing 'bubble wrap' appearance of the vaginal walls with multiple small gas-filled cysts

#### **Differential Diagnosis**
It is important to differentiate this benign condition from more serious pathologies:
*   Vaginal Cysts (Gartner’s duct cyst, Inclusion cyst) — these contain fluid, not gas.
*   [[Condyloma Acuminata]] (Warts).
*   [[Cervical Intraepithelial Neoplasia]] (CIN).
*   Vaginal Adenosis.

#### **Management**
The condition is benign and self-limiting. Treatment focuses on eradicating the underlying infection.

| **Modality** | **Details** |
| :--- | :--- |
| **Antibiotics** | **Systemic [[Metronidazole]]** or **Clindamycin** is the treatment of choice to target *Trichomonas* and anaerobes associated with Bacterial Vaginosis. <br> *Dose:* Metronidazole 400–500 mg BD for 7 days. |
| **Topical Therapy** | Vaginal creams (Clindamycin) can be used as an adjunct. |
| **Hygiene** | Local hygiene measures to prevent secondary infection. |
| **Resolution** | The cysts usually resolve spontaneously within a few weeks of effective antibiotic treatment. |

---
**Mnemonic for Features: "GAS"**
*   **G**as-filled cysts (CO2)
*   **A**ssociated with *Trichomonas* & *Gardnerella*
*   **S**ound of popping (crepitus) on exam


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
