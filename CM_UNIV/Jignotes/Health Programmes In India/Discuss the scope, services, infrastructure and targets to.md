---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 228
---

# Discuss the scope, services, infrastructure and targets to

### **National Urban Health Mission (NUHM)**

The **National Urban Health Mission (NUHM)** is a sub-component of the overarching National Health Mission (NHM), specifically designed to address the healthcare needs of the urban population with a dedicated focus on the urban poor and vulnerable sections. 

#### **1. Scope and Coverage**
*   **Geographical Coverage:** NUHM covers all state capitals, district headquarters, and other cities/towns with a population of **> 50,000** (as per the 2011 census) in a phased manner. Cities with a population below 50,000 fall under the purview of NRHM.
*   **Target Population:** 
    *   Urban poor populations living in *listed* and *unlisted slums*.
    *   Other vulnerable groups: Homeless, street children, rag-pickers, rickshaw pullers, sex workers, construction workers, and temporary migrants.
*   **Key Focus Areas:** Strengthening the public health capacity of Urban Local Bodies (ULBs) and placing a public health thrust on basic sanitation, clean drinking water, and vector control.

#### **2. Infrastructure and Manpower**
Unlike the rural health system, **Sub-centres are NOT established under NUHM**. Outreach services are instead provided through Auxiliary Nursing Midwives (ANMs) and Female Health Workers (FHWs) headquartered at the U-PHCs.

> [!warning] Diagram Alert
> A pyramid flowchart showing the hierarchical structure of NUHM from the community level (MAS & USHA) at the base to the U-CHC at the apex.

| **Health Facility / Worker** | **Population Norms** | **Key Characteristics & Infrastructure** |
| :--- | :--- | :--- |
| **Urban Social Health Activist (USHA)** | 1 per 1,000 - 2,500 population (approx. 200 - 500 households) | Acts as the community health volunteer and frontline link for the urban poor. |
| **Mahila Arogya Samiti (MAS)** | 1 per 250 - 500 population (approx. 50 - 100 households) | Community-based institution promoting effective participation. Receives an annual grant of ₹5,000. |
| **Urban Primary Health Centre (U-PHC)** | 1 per 50,000 population | Located within or near a slum (half km radius). For highly dense areas, 1 per 75,000; for isolated slums, 1 per 5,000 - 10,000 population. |
| **Urban Community Health Centre (U-CHC)** | 1 per 2,50,000 population (or >5 Lakh cities) | Functions as a satellite hospital for 4-5 U-PHCs. It is a 30–50 bedded facility. In metropolitan cities, 1 U-CHC per 5 Lakh population with 100 beds. |

#### **3. Services Provided**
*   **At U-PHC Level:** Provides routine OPD consultations, basic laboratory diagnosis, drug and contraceptive dispensing, Reproductive and Child Health (RCH) services, and counseling for communicable and non-communicable diseases. *No in-patient care is provided here*. 
*   **At U-CHC Level:** Provides in-patient services, medical care, minor surgical facilities, and institutional delivery. 
*   **Outreach Services:** Targeted directly at slum dwellers and vulnerable groups. Handled by ANMs who conduct immunization and ANC clinics at U-PHC on fixed days, and move to their respective slum areas on other days for outreach.
*   **Referral Linkages:** Existing hospitals (ULB maternity homes, medical colleges, and accredited private hospitals) act as referral points for trauma, mental health, complicated pregnancies, diabetes, and surgical cases.

> **Clinical Relevance:** 
> *U-PHCs are purposefully mandated to operate from **12 noon to 8 PM**.* This late-hour scheduling ensures that daily-wage laborers, migrant workers, and slum dwellers do not have to forfeit their daily earnings to seek medical care, thereby drastically improving health service acceptability and accessibility.

#### **4. Targets and Expected Outcomes**
The NUHM outlines specific, measurable goals to improve urban health metrics:
1.  **I**nfant Mortality Rate (IMR): Reduce by 40% in urban areas (down to 20 per 1000 live births).
2.  **M**aternal Mortality Ratio (MMR): Reduce by 50% in urban areas (down to 1 per 1000 live births).
3.  **T**otal Fertility Rate (TFR): Achieve a replacement level fertility of 2.1.
4.  **I**nstitutional Delivery: Achieve universal access to reproductive health, ensuring 100% institutional deliveries.
5.  **D**isease Control: Achieve all targets of existing national disease control programmes.

*Mnemonic to remember the NUHM Targets:*
Just remember **"My Indian Town Is Disease-free!" (MITID)**
*   **M** – **M**MR reduction by 50%
*   **I** – **I**MR reduction by 40%
*   **T** – **T**FR to reach 2.1
*   **I** – **I**nstitutional delivery to reach 100%
*   **D** – **D**isease control programme targets achieved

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
