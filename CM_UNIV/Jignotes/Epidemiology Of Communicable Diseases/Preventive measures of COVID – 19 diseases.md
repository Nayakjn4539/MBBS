---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 161
---

# Preventive measures of COVID – 19 diseases

### **Preventive Measures of COVID-19**

The prevention and control of COVID-19 rely on breaking the chain of transmission through community-level interventions, personal protective practices, and specific immunization. The cornerstone of public health response revolves around **COVID Appropriate Behaviour (CAB)**.

#### **1. General Preventive Measures (COVID Appropriate Behaviour)**
Public adherence to basic hygiene and distancing protocols is the primary line of defense. The government slogan *"Do gaj ki doori, mask hai jaroori"* perfectly summarizes this approach.

*   **Physical Distancing:** Maintain a distance of at least 6 feet (or 1 meter) in public places to avoid droplet transmission. 
*   **Use of Masks:** 
    *   Proper use of well-fitted masks (triple-layer surgical masks or N95 respirators) is mandatory. 
    *   Masks must cover the nose, mouth, and chin completely.
    *   Change masks every 6 hours or as soon as they become wet, and dispose of them properly as potentially infected medical waste.
*   **Hand Hygiene:** 
    *   Wash hands frequently with soap and water for **15–30 seconds**.
    *   Use alcohol-based hand sanitizers when soap is unavailable.
*   **Respiratory Etiquettes:** Cover the mouth and nose with a tissue or handkerchief while coughing or sneezing, and dispose of tissues immediately. Avoid spitting in open areas.
*   **Face Discipline:** Strictly avoid touching the eyes, nose, and mouth to prevent self-inoculation of the virus.

> [!warning] Diagram Alert
> Steps of hand washing technique with soap and water

#### **2. Specific Protection (Vaccination)**
Vaccination is a voluntary but highly recommended public health intervention to develop strong immune responses and limit the spread. Infected individuals should defer vaccination for 14 days after symptom resolution. 

**Table: Major COVID-19 Vaccines Used in India**
| **Vaccine Name** | **Type of Vaccine** | **Strain/Vector** | **Dosing & Administration** |
| :--- | :--- | :--- | :--- |
| **Covishield** | Recombinant Viral Vector | Chimpanzee adenovirus (CHAD-Ox1) | 2 doses, Intramuscular (12-16 weeks apart) |
| **Covaxin** | Whole Virion Inactivated | BBV152 strain | 2 doses, Intramuscular (28 days apart) |
| **Sputnik V** | Non-replicating Viral Vector | Adenovirus 26 & Adenovirus 5 | 2 doses, Intramuscular (21 days apart) |
| **Corbevax** | Protein Subunit | Receptor Binding Domain (RBD) | 2 doses, Intramuscular (>4 weeks apart) |
| **INCOVACC** | Recombinant Viral Vector | Replication deficient adenovirus | 2 doses, Intranasal (4 weeks apart) |

#### **3. Secondary Prevention: Isolation and Quarantine**
Rapid identification and segregation are crucial to contain clusters.
*   **Prompt Testing:** Immediate testing (RT-PCR or Rapid Antigen Test) upon the appearance of symptoms.
*   **Isolation:** Symptomatic or confirmed positive individuals must be immediately isolated at home or in dedicated COVID care facilities. 
*   **Quarantine:** All asymptomatic close contacts of a confirmed case must undergo strict quarantine for **14 days**.

#### **4. Infection Control in Healthcare Settings**
Healthcare workers are at high risk and must employ stringent measures.
*   **Standard and Droplet Precautions:** Must be strictly adhered to at all times.
*   **Personal Protective Equipment (PPE):** Use of N95/FFP2 respirators, heavy-duty gloves, face shields/goggles, and gowns is mandatory, especially during high-risk aerosol-generating procedures (e.g., intubation, bronchoscopy).
*   **Ventilation:** Procedures must be carried out in adequately ventilated rooms (natural or mechanical).

#### **5. Environmental Cleaning and Disinfection**
The SARS-CoV-2 virus can survive on inanimate surfaces for hours to days.
*   **General Surfaces:** High-touch surfaces (elevator buttons, table tops, doorknobs) and indoor office spaces must be mopped and disinfected regularly using **1% Sodium Hypochlorite** solution.
*   **Metallic Surfaces:** Use **70% Alcohol** to wipe down surfaces where bleach/hypochlorite is corrosive or unsuitable.
*   *<u>Contraindication</u>:* **Sanitization Tunnels** for humans are explicitly advised against by the WHO. Spraying disinfectants on humans does not eliminate the virus in the respiratory tract and can cause severe skin irritation and respiratory allergies. 

---

### **Mnemonic for COVID-19 Prevention**
To easily remember the core preventive measures, just remember: **"WASH COV"**
*   **W** - Wash hands frequently (15-30 seconds) 
*   **A** - Avoid touching your face, eyes, and nose 
*   **S** - Social distancing (Maintain 6 feet / *Do gaj*)
*   **H** - Hide your cough/sneeze (Use a mask or tissue)
*   **C** - Clean surfaces with 1% Sodium Hypochlorite
*   **O** - Observe quarantine (14 days) if exposed
*   **V** - Vaccinate yourself completely

---

### **Clinical Relevance**
*   **High-Risk Demographics:** Prevention is aggressively prioritized for vulnerable populations—specifically individuals **aged > 60 years**, pregnant women, and those with underlying co-morbidities (*Diabetes Mellitus, Hypertension, COPD, Chronic Kidney Disease, and Immunosuppression*). These groups possess a highly elevated risk of progressing to Severe Acute Respiratory Distress Syndrome (ARDS), septic shock, and multi-organ failure.
*   **Post-COVID Conditions (Long COVID):** The absolute best way to prevent the chronic fatigue, respiratory issues, and neurological deficits associated with "Long COVID" is to avoid the initial infection entirely by strictly adhering to CAB and getting fully vaccinated.
*   **Secondary Fungal Infections:** Strict prevention protocols (including the rational use of corticosteroids and broad-spectrum antibiotics) are essential in managing COVID-19 cases to prevent opportunistic and highly fatal secondary infections like **Mucormycosis (Black Fungus)**.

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
