---
status: pending
tags: []
subject: Community medicine
topic: Hospital Waste Management
up: 496
---

# Describe the method of treatment and disposal of

### <u>**Treatment and Disposal of Expired Medicines**</u>

Under the Bio-Medical Waste (BMW) Management Rules, expired and discarded medicines (including antibiotics, cytotoxic drugs, and items contaminated with them, such as glass or plastic ampoules/vials) require strict and specialized handling to prevent environmental contamination and misuse.

#### **1. Categorization and Segregation**
*   **BMW Category:** **Yellow**
*   **Color Coding & Container:** **<ins>Yellow coloured non-chlorinated plastic bags or containers</ins>**

#### **2. Standard Treatment and Disposal Methods**
The disposal pathway strictly depends on the type of pharmaceutical waste generated:

*   **General Expired Medicines:** These shall be either sent back to the manufacturer or disposed of by **incineration**.
*   **Cytotoxic Drugs and Contaminated Items:** These are highly hazardous and must be:
    *   Returned to the manufacturer or supplier.
    *   Sent to a common bio-medical waste treatment facility for **incineration at temperatures > 1200°C**.
    *   Subjected to **Plasma Pyrolysis at > 1200°C**.
    *   Disposed of safely via **Encapsulation**.

#### **3. The Process of Inertization**
*Inertization* is a highly recommended stabilization process for pharmaceutical waste and incineration ashes with high metal content. 
*   **Purpose:** It involves mixing the waste with cement and other binding substances to minimize the risk of toxic chemicals leaching and migrating into surface water or groundwater.
*   **Procedure:** A homogeneous mass is formed, and cubes or pellets are produced on-site, which are then safely transported to suitable storage sites or secured landfills.

**Composition for Inertization:**
| Component | Percentage (%) |
| :--- | :--- |
| **Pharmaceutical Waste** | 65% |
| **Lime** | 15% |
| **Cement** | 15% |
| **Water** | 5% |
*(Note: Refer to source)*

---

### 🧠 **Mnemonics to Remember!**

**1. Disposal Options for Expired Medicines:**
Just think: **"R.I.P. E.M."** *(Rest In Peace, Expired Medicines!)*
*   **R** - **R**eturn to manufacturer
*   **I** - **I**ncineration / **I**nertization
*   **P** - **P**lasma Pyrolysis (> 1200°C)
*   **E** - **E**ncapsulation
*   **M** - **M**anufacturer send-back (Priority)

**2. The Inertization Mixture Ratio:**
Think of a funny zoo: **"65 Phantoms, 15 Cats, 15 Lions, 5 Walruses"**
*   **65 Ph**antoms = **65% Ph**armaceutical waste
*   **15 C**ats = **15% C**ement
*   **15 L**ions = **15% L**ime
*   **5 W**alruses = **5% W**ater

---

### 🏥 **Clinical & Public Health Relevance**
*   **Toxicity & Leaching:** If expired medicines are simply dumped into municipal bins, toxic pharmaceutical compounds can leach into the soil and severely contaminate groundwater aquifers, harming the ecosystem and human populations.
*   **Antimicrobial Resistance (AMR):** Improper disposal of antibiotics into the environment (especially water bodies) exposes environmental flora to sub-therapeutic doses of antibiotics, accelerating the emergence of deadly multi-drug resistant bacterial strains. 
*   **Counterfeit Markets:** Discarding intact expired medicines without proper destruction (like shredding or incineration) provides a dangerous opportunity for scavengers/rag-pickers to retrieve, repackage, and illegally resell these ineffective drugs to unsuspecting patients, leading to therapeutic failures.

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
