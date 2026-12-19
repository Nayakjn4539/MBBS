---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 185
---

# Explain iceberg phenomenon with an example

### Iceberg Phenomenon of Disease

The **Iceberg Phenomenon** is an epidemiological concept that compares the pattern of disease in a community to an iceberg. It beautifully illustrates that the clinical cases we see in hospitals are just a tiny fraction of the actual disease burden, while a vast, hidden mass of undiagnosed disease lurks in the general population.

> [!warning] Diagram Alert
> A drawing of an iceberg floating in water. The tip above water is labeled "Symptomatic disease / What the physician sees". The water surface is labeled "Line of demarcation". The huge underwater portion is labeled "Pre-symptomatic, latent, carriers / What the physician does not see".

#### Components of the Iceberg
1. **The Floating Tip:** 
   * Represents the **clinical cases** showing clear signs and symptoms.
   * This is what the *clinician/physician* sees in everyday practice.
   * Tackled through *Diagnosis* and *Treatment*.
2. **The Submerged Portion:** 
   * Represents the **hidden mass of disease**.
   * Includes latent, inapparent, pre-symptomatic, subclinical cases, and undiagnosed carriers.
   * This vast portion is the concern of the *epidemiologist*.
   * Tackled through active *Screening* in the community.
3. **The Waterline:** 
   * Represents the **line of demarcation** between apparent (clinical) and inapparent (subclinical) infections.

#### Comparison: Tip vs. Submerged Portion

| Feature | The Floating Tip | The Submerged Portion |
| :--- | :--- | :--- |
| **Composition** | Symptomatic, clinical cases | Latent, inapparent, subclinical, carriers |
| **Visibility** | Visible to the healthcare system | Hidden from the healthcare system |
| **Primary Concern For** | Clinician / Physician | Epidemiologist / Public Health Worker |
| **Detection Method** | Diagnostic tests | Screening tests |
| **Level of Prevention** | Secondary & Tertiary | Secondary (Early detection) |

---

### Examples of the Iceberg Phenomenon

#### 1. Communicable Disease Examples
* **Poliomyelitis:** For every 1 clinical case of paralytic polio (the tip), there are up to 1000 subclinical/inapparent cases in children and 75 in adults serving as hidden carriers (the submerged portion).
* **Dengue:** The base of the pyramid consists of asymptomatic infections and mild undifferentiated fevers. Only the tip manifests as Classical Dengue Fever (DF), Dengue Hemorrhagic Fever (DHF), or Dengue Shock Syndrome (DSS).
* **Other examples:** Hepatitis A, Cholera, Typhoid, Diphtheria, and Japanese Encephalitis.

#### 2. Non-Communicable Disease (NCD) Examples
* **Hypertension (The "Rule of Halves"):** This is the classic NCD example. In any community, half of the hypertensive people are *unaware* of their condition. Of those aware, only half are being *treated*. Of those treated, only half are *adequately controlled*. The large pool of undiagnosed/uncontrolled individuals forms the massive submerged portion.
* **Malnutrition (PEM):** Severe cases like Marasmus and Kwashiorkor represent only the tip of the iceberg, while the majority of mild-to-moderate undernutrition cases escape the notice of health personnel.
* **Other examples:** Diabetes, Coronary Artery Disease, Obesity, and Mental illness.

---

### Diseases that DO NOT Show the Iceberg Phenomenon
Some diseases manifest clinically in almost 100% of infected individuals. They lack a subclinical or carrier state, meaning there is no "submerged" portion. 

> **Mnemonic:** **MTR** (These diseases are **M**uch **T**oo **R**eal to hide)
> * **M** = **M**easles
> * **T** = **T**etanus
> * **R** = **R**abies

---

### 💡 Clinical & Epidemiological Relevance
* **The "Clinician's Fallacy":** If health policies are designed solely based on hospital data (the tip), it creates an inaccurate view of the disease burden. 
* **Reservoir of Infection:** In communicable diseases, the hidden subclinical cases and carriers are epidemiologically *more dangerous* than clinical cases because they mingle freely in the community, silently transmitting the pathogen. 
* **Screening Justification:** The entire basis of population screening programs (like Pap smears for cervical cancer or blood sugar camps for diabetes) is to detect and address the submerged portion of the iceberg before it surfaces above the waterline.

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
