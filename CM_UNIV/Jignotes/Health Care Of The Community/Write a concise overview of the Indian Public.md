---
status: pending
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 362
---

# Write a concise overview of the Indian Public

### **Overview of Indian Public Health Standards (IPHS) for Community Health Centers (CHCs)**

The Community Health Center (CHC) constitutes the **secondary level of health care** in India and serves as the **First Referral Unit (FRU)** for Primary Health Centers (PHCs). The Indian Public Health Standards (IPHS) for CHCs were prescribed to provide optimal expert care to the community and to achieve and maintain an acceptable standard of quality of care. 

> [!warning] Diagram Alert
> Flowchart showing the 3-tier health care delivery system illustrating the referral linkage from Sub-Centres (Level 1) to Primary Health Centres (Level 2) to Community Health Centres (First Referral Unit) and up to District Hospitals

#### **1. Basic Norms and Infrastructure**
*   **Population Coverage:** 1,20,000 in plain areas; 80,000 in tribal, hilly, and backward areas.
*   **Referral Linkage:** Each CHC serves as a referral center for **4 PHCs**.
*   **Bed Strength:** A standard CHC is a **30-bedded** hospital.

---

#### **2. Assured Services under IPHS**
Every CHC is mandated to provide a set of "Assured Services" to the community. 

**Mnemonic:** To remember the essential services provided at a CHC, remember they provide **<u>C.O.M.P.L.E.T.E.</u>** Care!

*   **<u>C</u> - Child and Newborn Care:** Routine and emergency care of sick children, alongside essential newborn care.
*   **<u>O</u> - Obstetric & Gynaecological Care:** 24-hour delivery services (normal and assisted), Essential and Comprehensive Emergency Obstetric Care (including *Caesarean sections*), Safe abortion services, and full-range family planning (including laparoscopic services).
*   **<u>M</u> - Medical & Surgical Care:** 
    *   *Medicine:* Handling of routine cases and emergencies like Dengue/DHF, cerebral malaria, etc..
    *   *Surgery:* Incision and drainage, hernia, hydrocele, appendicitis, haemorrhoids, fistula, and emergencies like intestinal obstruction and haemorrhage.
*   **<u>P</u> - Programmes (National Health Programmes):** Integration and delivery of all NHPs.
    *   *RNTCP / NTEP:* Diagnostic microscopy centres and treatment services.
    *   *NVBDCP:* Diagnosis and management of malaria, filaria, dengue, JE, and kala-azar.
    *   *NLEP:* Diagnosis, treatment of leprosy reactions, and prevention of deformity.
    *   *NPCB:* Refraction services and cataract surgery with IOL implantation.
    *   *IDSP:* Functions as a peripheral surveillance unit.
*   **<u>L</u> - Laboratory Services:** Essential laboratory diagnostic services.
*   **<u>E</u> - ENT & Other Emergencies:** Management of emergencies like nasal packing for epistaxis, tracheostomy, and foreign body removal.
*   **<u>T</u> - Transport:** Assured referral transport services/ambulance.
*   **<u>E</u> - Extra Essential Support:** **Blood storage facility** (A crucial requirement for a CHC to be declared a functional FRU).

---

#### **3. Human Resource/Manpower Standards (IPHS 2010/2022)**

To execute these services effectively, IPHS prescribes a robust mix of specialist medical officers and support staff. 

**Table: Core Medical Personnel at a CHC**

| **Category** | **Specific Specialists Required** |
| :--- | :--- |
| **Basic Specialists (Core 4)** | 1. General Surgeon<br>2. Physician<br>3. Obstetrician/Gynaecologist<br>4. Paediatrician |
| **Additional/Proposed Specialists** | 5. Anaesthetist<br>6. Eye Surgeon (1 for every 5 CHCs)<br>7. Dental Surgeon<br>8. Specialist/Medical Officer of AYUSH |
| **Management & Support** | 9. Public Health Manager (Non-medical coordinator)<br>10. General Duty Medical Officers (At least 2 female doctors) |

*Note: The total medical personnel proposed for a fully functioning CHC under updated IPHS is 15-16, supported by an extensive paramedical and support staff including Staff Nurses, Pharmacists, Lab Technicians, Radiographers, and Ophthalmic Assistants.*

---

#### **4. Standard Treatment Protocols and Citizen's Charter**
*   **Standard Treatment Protocols:** IPHS mandates that guidelines and standard treatment protocols for all national programmes and locally common diseases be available and adhered to at all CHCs. This is considered the "Heart" of quality and cost of care.
*   **Citizen’s Charter:** A model charter must be implemented to provide a framework that enables citizens to know about the services available, their quality, and the grievance redressal mechanisms for denial or poor quality of services.

> **Clinical Relevance:** 
> *A CHC can only be certified as a fully functional **First Referral Unit (FRU)** if it possesses three critical determinants on a 24x7 basis: (1) Availability of Surgical interventions (Caesarean section capability), (2) Newborn care, and (3) A functional **Blood Storage Facility**. The presence of an **Anaesthetist** is heavily prioritized to make emergency obstetric surgeries a reality.*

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
