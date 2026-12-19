---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 117
---

# A 52-year-old man presents with a 3-week history

### **Clinical Diagnosis & Relevance**
Based on the classic presentation of a 3-week history of cough with expectoration, breathlessness, lethargy, and weight loss, the diagnosis is highly suggestive of **Pulmonary Tuberculosis (PTB)**. 

<u>*Clinical Relevance:*</u> Tuberculosis remains one of the deadliest infectious diseases globally and in India. Early identification of these hallmark symptoms is crucial because an untreated sputum-positive patient can infect 10 to 15 individuals in a single year, making it a severe public health hazard.

---

### **A) Epidemiology, Management, Prevention, and Control of Tuberculosis**

#### **1. Epidemiological Determinants**
*   **Agent Factor:** *Mycobacterium tuberculosis*. It is an obligate, facultative intracellular parasite, non-motile, and an acid-fast bacillus (AFB). 
*   **Natural Reservoir & Host:** Man is the only major reservoir of infection (specifically cases who are sputum smear-positive). It affects all age groups, with a higher prevalence in adult males.
*   **Environmental Factors:** Overcrowding, poor housing, indoor air pollution, under-nutrition, and lack of ventilation strongly favor its spread. 
*   **Mode of Transmission:** Airborne transmission via **droplet infection and droplet nuclei** generated when a sputum-positive patient coughs, sneezes, or talks.
*   **Risk of Human-to-Human Transmission:** **Extremely High.** A single untreated infectious person can spread the disease to 10-15 susceptible individuals annually. Fomites play no significant role in transmission.
*   **Incubation Period:** The time from receipt of infection to a positive tuberculin test ranges from **3 to 6 weeks**. Progression to active clinical disease may take weeks, months, or even years depending on host immunity.

#### **2. Clinical Picture**
*   **Persistent cough** for $\ge$ 2 weeks (often with purulent or blood-streaked expectoration).
*   **Continuous or evening rise of fever**.
*   Significant **weight loss** and loss of appetite.
*   Chest pain and breathlessness (in advanced stages or complications).
*   Night sweats and generalized lethargy.

#### **3. Diagnosis**
> [!warning] Diagram Alert
> Diagnostic Algorithm for Pulmonary TB detailing the steps from Sputum Smear Microscopy to CBNAAT and Liquid Culture

*   **Sputum Smear Microscopy:** The *method of choice* for screening. Requires two samples (Spot and Morning). Stained using **Ziehl-Neelsen (ZN) stain** or Light Emitting Diode Fluorescence Microscopy (LED-FM).
*   **CBNAAT (Cartridge Based Nucleic Acid Amplification Test):** Also known as GeneXpert. It is a rapid molecular test that detects *M. tuberculosis* and *Rifampicin resistance* within 90 minutes. Highly sensitive and specific.
*   **Line Probe Assay (LPA):** Detects resistance to both Isoniazid and Rifampicin.
*   **Culture:** Liquid culture (e.g., MGIT) is the gold standard for diagnosis and drug susceptibility testing.
*   **Radiography:** Chest X-ray is supportive but not definitive. Useful for smear-negative or pediatric cases. 

#### **4. Treatment and Management**
Under the national guidelines, treatment is given as **Fixed Dose Combinations (FDCs)** administered daily, categorized strictly by weight bands. 

| **Phase of Treatment** | **Duration** | **Drug Regimen** | **Description** |
| :--- | :--- | :--- | :--- |
| **Intensive Phase (IP)** | 2 Months (56 doses) | **H + R + Z + E** | Rapidly kills multiplying bacilli; renders patient non-infectious. |
| **Continuation Phase (CP)** | 4 Months (112 doses) | **H + R + E** | Eliminates dormant/persister bacilli; prevents relapse. |

*(H = Isoniazid, R = Rifampicin, Z = Pyrazinamide, E = Ethambutol)*

> **Mnemonic Time!** 🧠
> *To remember the first-line TB drugs and their main side effects, remember:*
> **"Really Irritating People Expectorate" (RIPE)**
> *   **R**ifampicin: **R**ed-orange urine
> *   **I**soniazid: **I**nsane/Neuropathy (needs Pyridoxine/Vit B6)
> *   **P**yrazinamide: **P**olyarthralgia/Purine (Uric acid increase)
> *   **E**thambutol: **E**yes (Optic neuritis/Red-Green color blindness)

#### **5. Vaccination and Prevention**
*   **Vaccination (BCG):** The *Bacille Calmette-Guérin* (BCG) vaccine is a live attenuated bacterial vaccine (Danish 1331 strain). 
    *   **Dose:** 0.1 ml (or 0.05 ml for newborns under 1 month).
    *   **Route:** Intradermal on the left upper arm.
    *   **Protection:** Protects against severe forms like TB meningitis and miliary TB in children.
*   **Chemoprophylaxis:** Isoniazid (INH) Preventive Therapy (IPT) is given for 6 months to high-risk contacts (children < 6 years) of sputum-positive cases and to People Living with HIV (PLHIV).
*   **Infection Control:** Isolation of infectious cases (chemical isolation via rapid treatment initiation), proper sputum disposal, and ensuring adequate ventilation and UV sunlight in households.

---

### **B) National Tuberculosis Elimination Programme (NTEP)**

Formerly known as RNTCP, the program was rebranded to **NTEP** to align with the global and national goals to proactively *eliminate* the disease.

#### **Vision and Goals**
*   **Vision:** A TB-free India with zero deaths, disease, and poverty due to TB.
*   **National Target:** End TB in India by **2025** (5 years ahead of the UN Sustainable Development Goals). 
*   **Specific Targets:** 80% reduction in incidence, 90% reduction in mortality, and 0% patients facing catastrophic expenditure due to TB.

#### **Key Strategies and Initiatives under NTEP**
1.  **Nodal Strategy (DTPB):** Detect - Treat - Prevent - Build.
2.  **NIKSHAY:** A web-enabled, case-based IT surveillance system for monitoring TB patients, tracking treatment adherence, and facilitating direct benefit transfers.
3.  **Nikshay Poshan Yojana:** A Direct Benefit Transfer (DBT) scheme providing financial incentive of **Rs. 500 per month** to all notified TB patients for nutritional support during their entire treatment duration.
4.  **99DOTS:** An IT-based adherence tool where patients give a "missed call" to a toll-free number hidden behind the blister pack after taking their daily medication, ensuring real-time monitoring.
5.  **Active Case Finding (ACF):** Conducting systematic door-to-door screening in clinically and socially vulnerable populations (e.g., slums, tribal areas, prisons).
6.  **Universal Drug Susceptibility Testing (UDST):** Policy to test all notified TB patients for drug resistance (using CBNAAT/Truenat) upfront to ensure proper management of Multi-Drug Resistant (MDR) and Extensively Drug-Resistant (XDR) TB.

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
