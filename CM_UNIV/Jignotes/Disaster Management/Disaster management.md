---
status: pending
tags: []
subject: Community medicine
topic: Disaster Management
up: 505
---

# Disaster management

### **Definition of Disaster**
A disaster is defined as a serious disruption of the functioning of a community or a society involving widespread human, material, economic, or environmental losses and impacts, **which exceed the ability of the affected community or society to cope using its own resources**. 

*Note:* A "hazard" is a dangerous phenomenon with the *potential* to cause damage, whereas a "disaster" is the actual event resulting in mass casualties or destruction. 

---

### **Classification of Disasters**
Disasters are primarily triggered by natural hazards or are human-induced (man-made).

| **Category** | **Sub-types & Examples** |
| :--- | :--- |
| **Natural Disasters** | 1. *Geophysical:* Earthquakes, Tsunamis, Volcanoes.<br>2. *Hydrological:* Floods, Landslides, Mudflows.<br>3. *Meteorological:* Cyclones, Storms, Tornadoes.<br>4. *Climatological:* Droughts, Wildfires, Extreme hot/cold.<br>5. *Biological:* Epidemics (Viral, bacterial, parasitic infections). |
| **Man-Made Disasters** | 1. *Accidental:* Transportation wrecks, building collapse, fires, industrial leaks (e.g., Bhopal Gas Tragedy, Chernobyl).<br>2. *Civil/Social:* Riots, demonstrations, forced refugee movements.<br>3. *Warfare:* Conventional, Nuclear, Biological, and Chemical (CBRN) warfare. |

---

### **The Disaster Management Cycle**
Disaster management is an ongoing, systematic process encompassing various phases before, during, and after a disaster strikes. 

> [!warning] Diagram Alert
> A circular flowchart of the Disaster Cycle showing the continuous sequence: Disaster Impact ➔ Response ➔ Rehabilitation ➔ Reconstruction ➔ Mitigation ➔ Preparedness ➔ returning to Disaster Impact

1. **Disaster Impact & Response (Emergency Phase):** Immediate search, rescue, first-aid, triage, and stabilization of victims. 
2. **Rehabilitation & Reconstruction (Recovery Phase):** Re-establishing water supply, basic sanitation, food safety, and rebuilding infrastructure.
3. **Disaster Mitigation:** Structural and non-structural measures designed to *prevent* hazards from causing emergencies or *lessen* their impact (e.g., land-use planning, enforcing building codes).
4. **Disaster Preparedness:** Long-term capacity-building activities (e.g., emergency drills, stockpiling resources, establishing warning systems) to ensure an orderly transition from relief to recovery.

---

### **Triage in Disasters**
*Triage* consists of rapidly classifying the injured based on the severity of their injuries and the **likelihood of their survival** with prompt medical intervention. 

**Clinical Relevance:** In mass emergencies, the standard clinical principle of "first come, first treated" is **<u>abandoned</u>**. Priority is instead given to victims who can gain maximum benefit from available skills and resources. Moribund patients requiring excessive attention with questionable benefits receive the lowest priority. 

**Color Coding System for Triage**

| **Color Code** | **Priority** | **Description & Action Required** |
| :--- | :--- | :--- |
| **RED** | **Highest** | Immediate resuscitation or limb/life-saving surgery required within the next 6 hours. |
| **YELLOW** | **Medium** | Moderately injured; possible resuscitation or surgery required in the next 24 hours. |
| **GREEN** | **Low** | Ambulatory patients with minor illnesses or injuries; can wait or be treated at home. |
| **BLACK** | **Least** | Dead or moribund patients with non-survivable injuries. |

> **💡 Mnemonic for Triage Colors (Highest to Lowest Priority):**
> **<u>R</u>**eally **<u>Y</u>**ellow **<u>G</u>**iraffes **<u>B</u>**urp 
> (**R**ed ➔ **Y**ellow ➔ **G**reen ➔ **B**lack)

---

### **Public Health Response & Disease Control Post-Disaster**
A major myth is that dead bodies immediately cause epidemics. The true threat comes from surviving populations living in overcrowded, unsanitary temporary settlements.

#### **1. Common Epidemics & Diseases**
*   **Most common disease reported post-disaster:** Acute Gastroenteritis (due to contaminated water).
*   **Other common infections:** Acute respiratory infections (pneumonia), Leptospirosis (due to rodent displacement/floodwaters), Rickettsiosis, Dengue, and Malaria.

#### **2. Environmental Sanitation & Water Quality**
*   The most practical and effective strategy for disease control is supplying **safe drinking water and proper excreta disposal**.
*   **Chlorination** is the first priority for water quality. In post-disaster phases, the level of free residual chlorine should be maintained at **> 0.7 mg/L** to ensure destruction of pathogens.

#### **3. Vaccination Strategies**
*   Routine mass vaccination for Cholera and Typhoid is **not** recommended.
*   **Tetanus:** Mass vaccination is unnecessary. Tetanus toxoid boosters are given based on individual wound assessments (if unimmunized or >5 years since last booster).
*   **Measles:** Measles is the **highest priority** among vaccinations for children living in congregate disaster camps because measles outbreaks are devastating and rapidly deplete Vitamin A stores. 

#### **4. Nutritional Deficiencies**
Disasters disrupt the food chain and distribution networks. Vulnerable groups (children, pregnant/nursing mothers) rapidly develop micronutrient deficiencies.
*   **Vitamin A Deficiency:** Highly common due to relief diets, diarrhea, and measles outbreaks.
*   **Other specific deficiencies:** Scurvy (Vitamin C), Anemia (Iron), and Pellagra (Vitamin B3).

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
