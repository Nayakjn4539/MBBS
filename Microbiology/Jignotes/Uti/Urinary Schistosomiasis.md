---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 596
---

# Urinary Schistosomiasis

Urinary schistosomiasis is a major parasitic infection caused by the blood fluke (trematode) known as **[[Schistosoma haematobium]]**. It is a major cause of endemic hematuria and is strongly associated with severe urological complications, including malignancies.

#### Etiology and Habitat
*   **Causative Agent:** **Schistosoma haematobium**
*   **Definitive Host:** Humans (harbor the adult stage).
*   **Intermediate Host:** Fresh water snail (Genera *Bulinus* or *Ferrissia*). Note: Unlike most other trematodes, schistosomes do not require a second intermediate host.
*   **Habitat in Humans:** Adult worms reside strictly in the **vesical venous plexus** surrounding the [[urinary bladder]].

> [!warning] Diagram Alert
> Life cycle of Schistosoma haematobium showing transmission via snail intermediate host, cercarial skin penetration, and migration to the vesical venous plexus

#### Morphology
*   **Adult Worms:** Unlike other leaf-like trematodes, schistosomes are elongated and cylindrical. The male has a gynecophoric canal (long groove) in which the slender female resides, allowing continuous mating.
*   **Eggs:** Highly characteristic. They are large, non-operculated, and possess a prominent **terminal spine**.
*   **Larval Stages:** Miracidium (ciliated, infects snails) and Cercaria (fork-tailed, free-swimming, infects humans).

#### Pathogenesis and Life Cycle
1.  **Infection:** Free-swimming cercariae released from snails penetrate the intact skin of humans wading or swimming in contaminated freshwater.
2.  **Migration:** The larvae shed their tails, enter the circulation as schistosomulae, and migrate to the liver to mature. 
3.  **Localization:** Adult worms migrate to the vesical venous plexus.
4.  **Egg Deposition:** The female lays eggs that penetrate the vascular walls and enter the bladder lumen, from where they are excreted in urine. 
5.  **Tissue Damage:** The migration and deposition of eggs trigger a vigorous inflammatory and granulomatous immune response, leading to mucosal damage, bleeding, and long-term fibrosis.

#### Clinical Features
The clinical presentation depends on the stage of the infection:

*   **Acute Stage:**
    *   **Cercarial dermatitis (Swimmer's itch):** An itchy maculopapular rash developing 2-3 days post-penetration.
    *   **Katayama fever:** A serum sickness-like illness occurring weeks later, characterized by fever, generalized lymphadenopathy, hepatosplenomegaly, and striking [[Pulmonary Eosinophilia|eosinophilia]].
*   **Chronic Stage (Urogenital manifestations):**
    *   **Painless terminal hematuria:** The most classic presenting symptom.
    *   Dysuria and increased urinary frequency.
*   **Complications:**
    *   Granulomatous inflammation leads to fibrosis, strictures, and subsequent **hydroureter** and **hydronephrosis**.
    *   Secondary bacterial infections leading to **[[chronic pyelonephritis]]**.
    *   **[[Squamous cell carcinoma]]** of the bladder: Chronic irritation and deposition of nitroso compounds (often from secondary bacterial infections) heavily predispose the patient to this malignancy. 

> **Mnemonic for Schistosoma haematobium pathology:** **S**chistosoma **H**aematobium causes **S**quamous cell carcinoma, **H**ematuria, and has a **S**pine at the **T**erminal end (**S**top **H**ere). 

#### Laboratory Diagnosis
Definitive diagnosis is based on the demonstration of the parasite or its antigens/antibodies.

**1. Urine Microscopy (Gold Standard)**
*   **Sample Collection:** The terminal portion of urine should be collected between **12 PM and 3 PM**, as this correlates with peak egg excretion.
*   **Preparation:** The urine is concentrated by centrifugation or membrane filtration.
*   **Finding:** Detection of non-operculated eggs with a characteristic **terminal spine**.

> [!warning] Diagram Alert
> Microscopic view of Schistosoma haematobium egg illustrating the prominent terminal spine at one pole

**2. Bladder Biopsy and Histopathology**
*   **Bladder mucosal biopsy** can demonstrate terminal spined eggs embedded in tissue with surrounding granulomas.

**3. Antigen Detection**
*   Detection of **Circulating cathodic antigen (CCA)** in urine.
*   Detection of **Circulating anodic antigen (CAA)** in serum.
*   *Advantage:* Rapid dipstick assays and ELISA tests are available and help distinguish active from past infections.

**4. Serology (Antibody Detection)**
*   Techniques include HAMA-FAST-ELISA, HAMA-EITB, IFA, and IHA.
*   *Limitation:* Cannot easily differentiate between past and current infections.

**5. Imaging**
*   **Ultrasonography (USG):** Detects structural abnormalities of the urinary tract, bladder wall thickening, and hydronephrosis.
*   **X-ray/CT:** Can detect calcified dead eggs in the bladder wall (often referred to as a "fetal head" appearance).

#### Treatment and Prevention

| Modality | Details |
| :--- | :--- |
| **Drug of Choice** | **[[Praziquantel]]** (20 mg/kg, given in two doses in 1 day). Highly effective against adult flukes. |
| **Surgical Management** | May be required for severe urinary tract strictures or bladder malignancies. |
| **Prevention** | Proper sanitary disposal of human excreta and urine. |
| **Vector Control** | Eradication of intermediate host snails using molluscicides (e.g., metaldehyde, iron/aluminum sulfate). |
| **Public Health** | Avoiding wading/swimming in endemic freshwater bodies (e.g., Nile Valley). |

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
