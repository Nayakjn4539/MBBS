---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 63
---

# Survaillance measures at ports for control of infectious

### **Surveillance Measures at Ports for Control of Infectious Diseases**

Surveillance at international ports (sea, air, and land) forms the first line of defense against the importation and exportation of infectious diseases across borders. In India, the administration of port quarantine and international health relations at all major seaports and international airports is directly controlled by the **Directorate General of Health Services (DGHS)**.

---

### **1. Core Components of Port Surveillance**

The surveillance measures applied at ports to prevent the spread of diseases, reservoirs, or vectors of disease are guided by the **International Health Regulations (IHR) 2005**. 

#### **A. Traveler Screening and Certification**
*   **Entry and Exit Screening:** Continuous screening of international travelers is conducted, especially during epidemics (e.g., exit screening for SARS and COVID-19) to reduce opportunities for further international spread.
*   **Checking Vaccination Certificates:** Travelers exposed to or passing through endemic zones of specific diseases (like Yellow Fever) must possess a valid *International Certificate of Vaccination* before being allowed entry into receptive areas.

#### **B. Quarantine and Isolation (Restriction of Movement)**
*   **Quarantine:** Applied by health authorities to a ship, aircraft, train, or road vehicle to limit the freedom of movement of well persons or domestic animals exposed to a communicable disease.
*   **Isolation:** If a traveler arrives before their vaccination certificate becomes valid, they are isolated in mosquito-proof wards until the certificate attains validity.

#### **C. Vector Surveillance and Control**
*   **Perimeter Control:** Airports and seaports must be kept absolutely free from the breeding of insect vectors (like *Aedes aegypti*) over an area extending at least **400 metres** around their perimeters.
*   **Aedes Aegypti Index:** This index is the ratio of houses/premises showing actual breeding of *Aedes aegypti* to the total houses examined. Under IHR, this index must be kept at **zero** at all international ports, and generally should not exceed **1%** in towns and seaports in endemic areas to ensure freedom from Yellow Fever. 
*   **Aerosol Spraying/Disinsection:** Aircraft and ships arriving from endemic areas are subjected to aerosol spraying with prescribed insecticides on arrival. The WHO requirement dictates using a low-pressure freon aerosol dispenser containing *0.4% pyrethrin and 30% DDT*. The doors must be kept closed for at least 5 minutes after spraying, which is done after luggage is stored but before passengers embark.

#### **D. Zoonotic and Rodent Control (Plague Surveillance)**
*   **Cargo Monitoring:** Special attention is given to containerized cargoes of grain and other food crops originating from areas with natural plague foci destined for international trade.
*   **Seaport/Airport Location:** Authorities keep a close watch on ports located near natural foci where wild and commensal rodents interact.
*   **Rat-Proofing:** Rat-proofing of ships has largely eliminated the risk of transmission via infected fleas and rats, though the freighting of containers remains a persistent threat requiring constant surveillance.

---

### **2. Disease-Specific Port Protocols**

| Disease | Specific Port Surveillance & Control Measures |
| :--- | :--- |
| **Yellow Fever** | Mandatory valid International Certificate of Vaccination. <br> Strict 6-day quarantine (maximum incubation period) in a mosquito-proof ward for unvaccinated individuals arriving from endemic zones. <br> Disinsection of aircrafts/ships and maintaining a 400-meter vector-free perimeter. |
| **Plague** | Monitoring of grain cargo for rodent infestations. <br> Enforcing rat-proofing of ships and stringent surveillance of port areas near natural epizootic foci. |
| **SARS / COVID-19** | Mandatory exit screening of international travelers departing from affected epidemic zones. <br> Contact tracing of co-passengers on international flights if a symptomatic probable case is identified. |

---

### **3. Diseases Under International Health Regulations (IHR)**

To ensure global health security, certain diseases are mandatorily notifiable to the WHO under the IHR framework. 

*   **Original Notifiable Diseases (IHR 1969):** <u>Cholera, Plague, and Yellow Fever</u>.
*   **Newly Added Diseases (IHR 2005):** All cases of the following four diseases must be automatically notified:
    1.  **Smallpox** 
    2.  **Poliomyelitis** (due to wild-type poliovirus) 
    3.  **SARS** (Severe Acute Respiratory Syndrome) 
    4.  **Human Influenza** (Novel/Re-emergent strains)

---

### **💡 Mnemonics for Exam Readiness**

To remember the comprehensive surveillance measures executed at international ports, remember the acronym **P.O.R.T.S.**:

*   **P** - **P**roofing of ships against rodents and rats (Plague control).
*   **O** - **O**utbreak notification under IHR 2005.
*   **R** - **R**estriction of movement (Quarantine & Isolation for unvaccinated travelers).
*   **T** - **T**raveler screening & checking International Vaccination Certificates.
*   **S** - **S**praying of aerosols (Disinsection) & maintaining a 400m vector-free zone.

To remember the *Diseases Notifiable under IHR 2005*, remember **"P.I.C.S. - P.L.Y."** (Like taking *pics* when you *fly*):
*   **P**olio (Wild)
*   **I**nfluenza (Human novel)
*   **C**holera
*   **S**ARS / **S**mallpox
*   **P**lague
*   **Y**ellow Fever

---

### **🩺 Clinical & Public Health Relevance**
Port surveillance acts as an epidemiological shield to prevent the introduction of **Exotic Diseases**—defined as diseases imported into a country where they do not otherwise occur. For instance, India is a *Yellow Fever receptive area* (vector *Aedes aegypti* and susceptible monkeys are abundant, but the virus is absent). A single imported case could trigger a massive exotic epidemic, making stringent port checks a matter of national security.

---

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step surveillance protocol for an international traveler arriving from a Yellow Fever endemic zone, starting from certificate checking to either immediate entry clearance or 6-day quarantine in a mosquito-proof ward.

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
