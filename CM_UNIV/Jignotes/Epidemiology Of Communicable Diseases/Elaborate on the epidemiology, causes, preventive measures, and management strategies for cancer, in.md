---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 171
---

# Elaborate on the epidemiology, causes, preventive measures, and management strategies for cancer, in

### **Epidemiology and Magnitude of Cancer**

Cancer is a group of diseases characterized by abnormal cell growth, the ability to invade adjacent tissues, and eventual death if unmanaged. It is experiencing a rapid epidemiological transition globally and in India, emerging as a leading cause of morbidity and mortality.

*   **Global Burden (2020):** Approximately 19.29 million new cases and 9.95 million deaths were reported worldwide. 
*   **Indian Burden (2020):** India reported an estimated 1.32 million new cases and 0.85 million deaths. 
*   **Most Common Cancers in India:**
    *   **Males:** Lip/oral cavity, Lung, Stomach, Colorectum, Oesophagus.
    *   **Females:** Breast, Cervix-uteri, Ovary, Lip/oral cavity, Colorectum.

### **Epidemiological Determinants (The Triad)**

Cancer has a multifactorial aetiology, with environmental factors responsible for 80% to 90% of all human cancers.

**1. Agent Factors (Carcinogens)**
*   **Chemical Agents:** Tobacco (chewing/smoking) is the major cause of lung, oral, and laryngeal cancers, responsible for 90% of oral cancers in South East Asia. Occupational exposure includes aniline dyes/benzidine (bladder cancer), asbestos (mesothelioma), and benzene (leukemia).
*   **Biological Agents (Viral Transmission):** *Human-to-human transmission* of oncogenic viruses includes HPV (Cervical and anogenital cancers), HBV/HCV (Hepatocellular carcinoma), and Epstein-Barr Virus (Burkitt’s lymphoma).
*   **Physical Agents:** Ionizing radiation (leukemia, skin cancer) and chronic thermal irritation (e.g., Kangri cancer in Kashmir due to carrying hot coal pots).
*   **Nutritional Agents:** Smoked fish (stomach cancer), high animal fat (breast/colon cancer), low dietary fiber (colorectal cancer), and alcohol (liver/esophageal cancer).

**2. Host Factors**
*   **Age & Sex:** Incidence rises steeply with age due to cumulative exposure to carcinogens. Males generally have higher rates (due to smoking), except for breast and reproductive tract cancers.
*   **Genetic Constitution:** Familial predisposition plays a role; individuals with Blood Group A have a 20% higher risk of gastric cancer, and Down's syndrome increases the risk of leukemia.

**3. Environmental Factors**
Air pollution, ozone depletion (skin cancer), and socio-cultural habits (e.g., early marriage/multiple partners increasing cervical cancer risk, reverse smoking or *Chutta* causing palatal cancer) heavily dictate cancer distribution. 

*   **Latent Period (Incubation):** The pre-clinical latency period spans **10 to 25 years** from the initial carcinogenic exposure to clinically manifest disease.

> [!warning] Diagram Alert
> Flowchart depicting the multifactorial web of causation for cancer linking biological, environmental, and host risk factors to cellular pathogenesis

### **Clinical Picture: Early Warning Signs**

> **🌟 Mnemonic for Danger Signals of Cancer: "CANCER BL"**
> *   **C**hange in a wart or mole
> *   **A**ltered digestive and bowel habits (Persistent)
> *   **N**on-healing swelling or sore
> *   **C**ough or hoarseness (Persistent)
> *   **E**xcessive loss of blood from any natural orifice
> *   **R**eproductive tract unusual bleeding (during/outside monthly period)
> *   **B**reast lump or hard area
> *   **L**oss of weight (Unexplained)

### **Screening and Diagnosis**

*Clinical Relevance:* Screening must be targeted at high-risk groups (e.g., sex workers for cervical cancer, chronic smokers for lung cancer) during the lead time to improve prognosis.

| **Cancer Type** | **Screening Method** | **Confirmatory Diagnosis** |
| :--- | :--- | :--- |
| **Cervical Cancer** | Papanicolaou (Pap) Smear, VIA (Visual Inspection with 5% Acetic Acid) | Colposcopy-guided biopsy |
| **Breast Cancer** | Breast Self Examination (BSE), Mammography | Fine Needle Aspiration/Biopsy |
| **Oral Cancer** | Bimanual oral examination | Tissue biopsy |
| **Prostate Cancer** | Digital Rectal Examination (DRE), PSA levels | Transrectal biopsy |
| **Colorectal Cancer** | Fecal occult blood test | Colonoscopy & biopsy |

### **Levels of Prevention and Management Strategies**

**1. Primordial & Primary Prevention**
*   **Health Promotion:** Public education on the dangers of tobacco and alcohol, promoting high-fiber diets, and maintaining personal/genital hygiene.
*   **Specific Protection:** 
    *   *Vaccination:* Hepatitis B vaccine (prevents hepatocellular carcinoma) and HPV vaccine (Cervarix/Gardasil given at 9-26 years to prevent cervical cancer).
    *   *Occupational safety:* Eliminating industrial carcinogens, enforcing protective gear, and providing adequate ventilation.
    *   *Legislation:* Strict enforcement of the COTPA Act (Cigarettes and Other Tobacco Products Act) prohibiting smoking in public places.

**2. Secondary Prevention (Early Diagnosis & Treatment)**
*   **Cancer Registration:** Maintaining Hospital-based and Population-based cancer registries to track incidence and evaluate diagnostic programs.
*   **Treatment Modalities:** A multi-modality approach combining surgery (e.g., lumpectomy/mastectomy), radiotherapy, chemotherapy, immunotherapy, and targeted biological agents (e.g., Trastuzumab for HER2-positive breast cancer).

**3. Tertiary Prevention**
*   **Disability Limitation:** Reconstructive surgery (e.g., after mastectomy or facial-deforming jaw surgery) and customized prostheses.
*   **Rehabilitation & Palliative Care:** Psychological counseling to adapt to colostomies/amputations. Home-based palliative care with oral morphine for advanced, terminal stages, upholding the right to freedom from cancer pain.

### **National Programs: NPCDCS & NCCP**

The **National Programme for Prevention and Control of Cancer, Diabetes, Cardiovascular Diseases and Stroke (NPCDCS)** integrates cancer control into primary healthcare. 

*   **Sub-centre Level:** Opportunistic screening, health promotion for behavioral change, and referral of suspected cases to higher centers.
*   **Community Health Centre (CHC) Level:** Diagnosis and management at designated NCD clinics, with home visits by nurses for bedridden patients.
*   **District Hospital Level:** Day-care chemotherapy (drugs provided for 100 patients/year), laboratory investigations (mammography), and home-based palliative care.
*   **Tertiary Care:** Regional Cancer Centres (RCCs) and State Cancer Institutes provide complex diagnostic and therapeutic interventions, alongside research and training. 

Furthermore, the **National Cancer Control Programme (NCCP)** runs decentralized NGO schemes to fund IEC (Information, Education, and Communication) activities and early detection drives.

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
