---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 89
---

# Criteria for surveillance as per the International Health

### **Criteria for Surveillance under International Health Regulations (IHR) 2005**

The **International Health Regulations (IHR, 2005)** are a legally binding international instrument designed to help countries collaborate to save lives and livelihoods caused by the international spread of diseases and other health risks. The core aim of the IHR is to ensure maximum security against the international spread of diseases with the minimum interference with world traffic and trade.

#### **1. Scope and Core Criteria**
*   **Broadened Scope:** The IHR (2005) significantly broadened the scope of the older IHR (1969) regulations. While the 1969 regulations were primarily intended to monitor and control only six specific serious infectious diseases, the 2005 regulations cover existing, new, and re-emerging diseases, including emergencies caused by non-infectious disease agents.
*   **Public Health Emergency of International Concern (PHEIC):** The fundamental criterion for deciding whether to notify public health events to the World Health Organization (WHO) under the IHR 2005 is evaluating if the event constitutes a **PHEIC**. 
*   **Core Capacities:** Member states are required to develop and maintain core public health capacities for surveillance and response to detect, assess, notify, and report events.

#### **2. Disease Notification Categories**
The IHR relies on an explicit algorithm to determine what gets reported. Certain diseases are deemed so dangerous that a single case automatically triggers an international notification.

| Category | Specified Diseases |
| :--- | :--- |
| **Automatically Notifiable (IHR 2005)** | • Smallpox <br> • Poliomyelitis (due to wild-type poliovirus) <br> • Severe Acute Respiratory Syndrome (SARS) <br> • Human Influenza (new or re-emerging strains) |
| **Historically Notifiable (IHR 1969)** | • Plague <br> • Yellow fever <br> • Cholera *(Note: Since 2005, international notification of cholera is no longer strictly mandatory)* |
| **Under International Surveillance** | • Louse-borne typhus fever <br> • Relapsing fever <br> • Malaria <br> • Rabies <br> • Salmonellosis |

*(Note: Under IHR 2005, any confirmed case of the four automatically notifiable diseases must be immediately reported to the WHO. Cholera, plague, and yellow fever were the classic three diseases notifiable under the older IHR 1969 guidelines.)*

#### **3. Exceptions and Special Rules**
*   **Cholera:** Despite its historical significance as a globally monitored disease, under the newer framework since 2005, cholera notification is no longer mandatory internationally.
*   **Yellow Fever Certification:** IHR sets strict rules regarding Yellow Fever. Travelers entering "Yellow Fever receptive" areas must possess a valid International Certificate of Vaccination. In 2014, the World Health Assembly amended the IHR (2005) to stipulate that the period of protection afforded by the yellow fever vaccination is *lifelong*, changing the validity of the certificate from 10 years to the duration of the life of the person vaccinated.

---

**Mnemonic to remember the 4 Automatically Notifiable Diseases under IHR 2005:**
Think of a highly contagious, dramatic scenario: **"<u>S</u>uper <u>P</u>oisonous <u>I</u>nfectious <u>S</u>neezes!"**
*   **<u>S</u>**uper = **S**mallpox
*   **<u>P</u>**oisonous = **P**oliomyelitis (wild-type)
*   **<u>I</u>**nfectious = **I**nfluenza (Human/Novel)
*   **<u>S</u>**neezes = **S**ARS

---

**Clinical & Public Health Relevance:**
*Timely identification and reporting of a PHEIC under the IHR 2005 are critical for global health security.* When a local clinician or epidemiologist correctly identifies and reports an outbreak (like Zika virus, SARS, or novel Influenza) to the National Centre for Disease Control (NCDC), it triggers international notification. This allows rapid mobilization of global resources, such as the **Global Outbreak Alert and Response Network (GOARN)**, to contain the pathogen before it crosses international borders. 

> [!warning] Diagram Alert
> A flowchart depicting the IHR 2005 Decision Instrument algorithm, showing the step-by-step criteria (public health impact, unusual/unexpected nature, risk of international spread, risk of travel/trade restrictions) used to determine if an event is a Public Health Emergency of International Concern (PHEIC)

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
