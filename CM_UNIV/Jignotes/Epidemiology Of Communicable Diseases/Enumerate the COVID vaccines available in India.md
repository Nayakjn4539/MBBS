---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 137
---

# Enumerate the COVID vaccines available in India

### **COVID-19 Vaccines Available in India**

The Central Drugs Standard Control Organization (CDSCO) has granted permissions to several COVID-19 vaccines for restricted use in emergency situations to combat the pandemic in India. 

> [!warning] Diagram Alert
> Flowchart classifying COVID-19 vaccines in India based on their platform/type (e.g., Viral Vector, Inactivated, mRNA, DNA, Protein Subunit)

#### **Classification of COVID-19 Vaccines in India**

| Vaccine Name | Vaccine Platform | Manufacturer / Importer | Route of Administration |
| :--- | :--- | :--- | :--- |
| **Covishield** | Viral Vector (Recombinant Chimpanzee Adenovirus ChAdOx1) | Serum Institute of India (SII) | Intramuscular (IM) |
| **Covaxin** | Whole Virion Inactivated Coronavirus | Bharat Biotech International Ltd. | Intramuscular (IM) |
| **Sputnik V** | Viral Vector (Human Adenovirus 26 & 5) | Gamaleya Research Institute / Dr. Reddy's Lab | Intramuscular (IM) |
| **INCOVACC** | Viral Vector (Recombinant replication-deficient adenovirus) | Bharat Biotech | Intranasal |
| **ZyCoV-D** | DNA-based vaccine | Zydus Cadila Ltd. | Intradermal / IM |
| **Corbevax** | Protein Subunit (Receptor Binding Domain - RBD) | Biological E | Intramuscular (IM) |
| **Moderna** | mRNA (mRNA-1273) | Cipla Limited (Importer) | Intramuscular (IM) |
| **Janssen** | Viral Vector (Adenovirus Ad26) | Johnson & Johnson | Intramuscular (IM) |

***

#### **Detailed Epidemiological & Clinical Profiles of Major Vaccines**

**1. Covishield**
*   **Strain/Type:** Recombinant chimpanzee adenovirus vector vaccine (ChAdOx1 nCoV-19).
*   **Dosing Schedule:** Two doses administered **12–16 weeks apart**.
*   **Storage:** 2°C to 8°C.
*   **Side Effects:** Injection site pain, fatigue, myalgia, pyrexia, chills, and nausea. Extremely rare events of demyelination disorders have been noted. 

**2. Covaxin**
*   **Strain/Type:** Whole virion inactivated coronavirus vaccine (BBV-152 strain).
*   **Dosing Schedule:** Two doses administered **28 days apart**.
*   **Target Group:** Approved for individuals $\ge$ 18 years, and specifically approved as the primary option for the **15–18 years age group**.
*   **Storage:** 2°C to 8°C.

**3. Sputnik V (Gam-COVID-Vac)**
*   **Strain/Type:** Non-replicating viral vector vaccine. Uniquely uses **two different vectors** (Adenovirus 26 for the first dose and Adenovirus 5 for the second) to provide long-lasting immunity.
*   **Dosing Schedule:** Two doses administered **21 days apart**.
*   **Storage:** 2°C to 8°C.

**4. INCOVACC (BBV154)**
*   **Strain/Type:** Recombinant replication-deficient adenovirus vectored vaccine with a prefusion stabilized spike protein.
*   **Significance:** It is the **first approved nasal vaccine** produced in India.
*   **Dosing Schedule:** Two dose schedule with a gap of **4 weeks** for individuals aged > 18 years.

**5. Corbevax**
*   **Strain/Type:** Recombinant protein subunit vaccine (version of the receptor binding domain - RBD) with an Alum adjuvant.
*   **Target Group:** Specifically indicated for the **12–14 years age group**.
*   **Dosing Schedule:** 0.5 mL, IM, 2 doses with **>4 weeks gap**.

**6. ZyCoV-D**
*   **Strain/Type:** DNA-based COVID-19 vaccine. 

**7. mRNA Vaccines**
*   **Moderna (mRNA-1273):** Two doses given IM, 1 month apart. Requires stringent freezing storage temperatures between -25°C and -15°C.
*   **Pfizer-BioNtech:** Messenger RNA vaccine given in two doses, 3 weeks apart. Requires ultra-cold storage at -70°C.

***

#### **💡 Mnemonic to Remember the Vaccines**
**"<u>C</u>razy <u>C</u>orona <u>S</u>tops <u>I</u>n <u>Z</u>ydus <u>M</u>edicals"**
*   **C** = **C**ovishield
*   **C** = **C**ovaxin (and **C**orbevax)
*   **S** = **S**putnik V
*   **I** = **I**NCOVACC
*   **Z** = **Z**yCoV-D
*   **M** = **M**oderna (and mRNA vaccines)

***

#### **🏥 Clinical Relevance & Public Health Guidelines**
*   **Interchangeability:** COVID-19 vaccines are **not interchangeable**; an individual must complete their entire vaccination schedule using only one type of vaccine.
*   **Post-Infection Vaccination:** Individuals infected with COVID-19 should defer their vaccination for **14 days after the resolution of symptoms** to prevent spreading the virus at the vaccination site. 
*   **Pregnancy and Lactation:** Current national guidelines highly recommend COVID-19 vaccination for all lactating mothers and pregnant women at any stage of pregnancy, as the benefits vastly outweigh potential risks to the mother and fetus.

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
