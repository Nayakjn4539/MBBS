---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 62
---

# What are the international health regulations in use

### **International Health Regulations (IHR) for Disease Control**

The **International Health Regulations (IHR)** are a legally binding international instrument of international law adopted by the World Health Organization (WHO) to help countries work together to save lives and livelihoods caused by the international spread of diseases and other health risks. 

#### **Aims and Objectives**
*   To ensure maximum security against the international spread of diseases.
*   To achieve this with the **_minimum interference with world traffic and international trade_**.
*   To establish a coordinated global response to a *Public Health Emergency of International Concern (PHEIC)*.

> [!warning] Diagram Alert
> Flowchart illustrating the algorithm of reporting a Public Health Emergency of International Concern (PHEIC) from a local national health authority to the WHO under IHR guidelines

---

### **Evolution of IHR: 1969 vs. 2005**

| Feature | IHR (1969) | IHR (2005) |
| :--- | :--- | :--- |
| **Scope** | Extremely narrow; primarily intended to monitor and control six serious infectious diseases. | Broadened scope covering existing, new, and re-emerging diseases, including non-infectious agents. |
| **Notifiable Diseases** | Originally 6 (Cholera, Plague, Yellow fever, Smallpox, Relapsing fever, Typhus). Later reduced to only **3** (Cholera, Plague, Yellow Fever). | Requires automatic notification of **4 specific diseases**, plus any event that may constitute a PHEIC. |
| **Response** | Reactive and barrier-based (Quarantine at borders). | Proactive, risk-based approach with continuous surveillance and capacity building. |

---

### **Diseases Under International Health Regulations (IHR)**

Under the current IHR guidelines, certain diseases are strictly under international surveillance and must be automatically notified to the WHO:

1.  **S**mallpox (Even a *single case* must be immediately notified to WHO)
2.  **P**oliomyelitis (due to wild-type poliovirus)
3.  **I**nfluenza (Human, novel or pandemic strains)
4.  **C**holera
5.  **Y**ellow Fever
6.  **P**lague
7.  **S**evere Acute Respiratory Syndrome (SARS)

> **🔥 Mnemonic to remember diseases under IHR:**
> *"**SPICY PS** makes international travellers sneeze!"*
> **S**mallpox | **P**oliomyelitis | **I**nfluenza | **C**holera | **Y**ellow Fever | **P**lague | **S**ARS

#### **Quarantinable Diseases (CDC Guidelines)**
In addition to IHR notifications, specific highly dangerous diseases warrant strict international quarantine:
*   **D**iphtheria
*   **P**lague
*   **Y**ellow Fever
*   **S**mallpox
*   **I**nfectious Tuberculosis (TB)
*   **V**iral Hemorrhagic Fevers (e.g., Ebola, Lassa, Marburg, Crimean-Congo)
*   **S**evere Acute Respiratory Syndrome (SARS)

> **🔥 Mnemonic to remember Quarantinable Diseases:**
> *"**D**on't **P**ut **Y**ellow **S**ocks **I**n **V**iral **S**oup!"*
> (**D**iphtheria, **P**lague, **Y**ellow Fever, **S**mallpox, **I**nfectious TB, **V**iral Hemorrhagic Fevers, **S**ARS)

---

### **Key Public Health Measures Under IHR**

**1. Travel & Trade Regulations (Vaccination Certificates)**
*   A valid **International Certificate of Vaccination** is required for travellers exposed to specific risks.
*   **_Yellow Fever is currently the ONLY disease_** for which an international vaccination certificate is mandatorily required for international travel.
*   **Validity Update:** The validity of the Yellow Fever vaccination certificate was recently changed from 10 years to the **entire duration of the life of the person vaccinated** (effective legally from 11th July 2016). The certificate becomes valid 10 days after the date of vaccination. 

**2. Vector Control at Ports of Entry**
*   All international airports and seaports must be kept absolutely free from mosquito breeding for a perimeter distance of at least **400 meters**.
*   Aircraft and ships arriving from endemic areas undergo strict aerosol insecticide spraying.
*   The ***Aedes aegypti* index** must be kept strictly **below 1%** at airports and seaports to prevent the importation of Yellow Fever.

**3. Quarantine and Isolation**
*   **<u>Quarantine</u>:** The restriction of movement of *apparently healthy* individuals who have been exposed to a communicable disease. It is applied for the **longest usual incubation period** of the disease. For example, a traveler arriving from a Yellow Fever endemic zone without a valid certificate is quarantined for **6 days**.
*   **<u>Isolation</u>:** The physical separation of *infected* individuals for the **period of communicability** to prevent transmission to susceptible hosts. 

**4. Epidemiological Surveillance**
Continuous scrutiny of all aspects of disease occurrence and spread is mandatory. WHO operates the *Weekly Epidemiological Record (WER)* and *Automatic Telex Reply Service (ATRS)* to collect and disseminate information globally regarding diseases subject to IHR.

---

### **Clinical & Public Health Relevance**
The true clinical value of IHR is to safeguard global health infrastructure against catastrophic pandemics. During the **COVID-19 pandemic**, IHR frameworks guided the world on border restrictions, containment zones, and the sharing of genomic sequencing data of SARS-CoV-2. A failure to comply with IHR reporting significantly increases the risk of local outbreaks transforming into unmanageable global pandemics, disrupting international economics, travel, and healthcare delivery.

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
