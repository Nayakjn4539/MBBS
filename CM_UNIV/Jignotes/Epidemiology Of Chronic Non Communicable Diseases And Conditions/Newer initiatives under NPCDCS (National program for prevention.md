---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 221
---

# Newer initiatives under NPCDCS (National program for prevention

### **<u>Newer Initiatives Under NPCDCS</u>** 
*(National Programme for Prevention and Control of Cancer, Diabetes, Cardiovascular Diseases and Stroke)*

To broaden its scope and address the rising burden of comorbidities, the Government of India has introduced several key new initiatives under the NPCDCS framework. 

#### **1. Intervention for Rheumatic Heart Disease (RHD)**
*   **Integration:** Coordinated jointly under NPCDCS and the **Rashtriya Bal Swasthya Karyakram (RBSK)**.
*   **Core Focus:** Early screening, prevention, and control of Rheumatic Heart Disease among children and adolescents to halt the progression of long-term valvular and cardiovascular complications.

#### **2. Integration of AYUSH**
*   **Strategy:** Mainstreaming and integrating the **AYUSH** (Ayurveda, Yoga & Naturopathy, Unani, Siddha, and Homeopathy) system of medicine with NPCDCS.
*   **Core Focus:** Promoting holistic health, lifestyle modifications, and wellness practices (such as yoga and dietary changes) to prevent and manage chronic non-communicable diseases.

#### **3. Integration with RNTCP (now NTEP)**
*   **Strategy:** A joint collaboration between NPCDCS and the Revised National Tuberculosis Control Programme (RNTCP).
*   **Core Focus:** Articulating a unified national strategy for the management of **TB and Diabetes comorbidities**. This involves a bi-directional screening approach where all TB patients are screened for Diabetes, and high-risk Diabetic patients are actively screened for Tuberculosis.

---

### **<u>Summary of Newer Initiatives</u>**

| **New Initiative** | **Collaborating Programme/Sector** | **Target Focus Area** |
| :--- | :--- | :--- |
| **Rheumatic Heart Disease Control** | **RBSK** *(Rashtriya Bal Swasthya Karyakram)* | Pediatric and adolescent cardiovascular health |
| **Alternative Medicine Integration** | **AYUSH** | Holistic wellness, preventive care, and lifestyle modification |
| **TB-Diabetes Comorbidity Management** | **RNTCP** *(now NTEP)* | Bi-directional screening and combined management of co-infections |

---

### **<u>Mnemonic for Easy Recall</u>**
**"<u>A</u> <u>R</u>at <u>R</u>uns"**
*   **<u>A</u>**YUSH Integration
*   **<u>R</u>**NTCP Integration (for TB-Diabetes comorbidity)
*   **<u>R</u>**heumatic Heart Disease Control (with RBSK)
*(Funny tip: Picture an obese, diabetic Rat running on a treadmill while doing Yoga to prevent heart disease!)*

---

### **<u>Clinical Relevance</u>**
*   *TB-Diabetes Bi-directional Screening:* Diabetes significantly depresses cell-mediated immunity, making patients highly susceptible to *Mycobacterium tuberculosis*. Conversely, an active TB infection can severely worsen glycemic control. In routine clinical practice, screening newly diagnosed Tuberculosis patients for Diabetes Mellitus (and vice versa) prevents delayed diagnosis, treatment failure, and relapses.
*   *RHD Prevention:* Prompt identification and antibiotic treatment of Streptococcal pharyngitis at the primary care level is crucial to prevent progression to Rheumatic Fever and subsequent permanent cardiac valve damage.

> [!warning] Diagram Alert
> Flowchart depicting the bi-directional screening pathway between NPCDCS NCD clinics (Diabetes screening) and NTEP/RNTCP designated microscopy centers (Tuberculosis screening)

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
