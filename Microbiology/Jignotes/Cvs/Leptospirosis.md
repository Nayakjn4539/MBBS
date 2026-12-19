---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 491
---

# Leptospirosis

### Leptospirosis (Weil's Disease)

Leptospirosis is a zoonotic infection caused by pathogenic spirochetes of the genus *[[Leptospira]]*.

#### Etiology and Morphology
*   **Agent**: The primary pathogenic species is *[[Leptospirosis\|Leptospira interrogans]]*, which causes leptospirosis or Weil's disease involving the liver and kidneys, while *Leptospira biflexa* exists as an environmental saprophyte.
*   **Appearance**: They are very thin, flexible, spirally coiled spirochetes measuring 6–20 μm by 0.1 μm. They are characterized by numerous, tightly coiled spirals with distinct hooked ends that resemble an umbrella handle.
*   **Staining**: Because they are extremely delicate and thin, they do not take up standard Gram stains and must be visualized using a dark ground microscope, [[phase contrast microscope]], or via silver impregnation staining.

#### Epidemiology and Transmission
*   **Reservoir**: Various wild and domestic animals (such as rodents, dogs, and pigs) act as carriers. 
*   **Transmission**: Humans are infected following contact with or ingestion of food, water, or soil contaminated by infected animal urine. 
*   **Environmental Survival**: The organisms can survive for several weeks in stagnant water but are highly sensitive to drying.
*   **Alternative Names**: Weil's disease, infectious jaundice, marsh fever, and swineherd's disease. 

> [!warning] Diagram Alert
> Flowchart demonstrating the transmission cycle of Leptospira from animal reservoirs excreting infected urine into fresh water, followed by human infection via mucous membranes or abraded skin during water exposure

#### Clinical Manifestations
The disease typically follows a biphasic clinical course: an initial septicemic stage followed by an immune stage.
*   **General Symptoms**: Patients present with high-grade fever, headache, severe myalgia (characteristically marked calf muscle tenderness), abdominal pain, and conjunctival suffusion. 
*   **Severe Disease (Weil's Disease)**: Manifests with hepatic dysfunction (jaundice and elevated liver enzymes), [[Acute renal failure|renal failure]] (oliguria, raised serum urea and creatinine), and bleeding tendencies such as petechiae, [[Hemorrhagic Disorders|purpura]], and pulmonary hemorrhage.

**Table: Clinical Stages of Leptospirosis**
| Feature | Septicemic stage (3–10 days) | Immune stage (10–30 days) |
| :--- | :--- | :--- |
| **Pathology** | Active multiplication of organisms in blood and tissues | Host immune response and antibody production |
| **Clinical Findings** | High-grade fever, headache, myalgia, conjunctival suffusion, hemorrhages, jaundice, renal failure | Aseptic meningitis, [[Anterior Uveitis\|uveitis]], [[Optic Neuritis]], rash, fever, [[Inherited Peripheral Neuropathy\|peripheral neuropathy]] |
| **Isolation Specimen** | Blood and [[cerebrospinal fluid]] | Urine |
| **Serum IgM** | Absent | Present |
| **Antibiotic Response** | Susceptible to antibiotics | Refractory to treatment |

#### Laboratory Diagnosis
*   **Specimen Collection**: Blood and cerebrospinal fluid are the preferred specimens during the first 10 days of infection. Urine is the ideal specimen between 10 and 30 days, as large numbers of organisms are shed by the diseased kidneys.
*   **Microscopy**: Diagnosis can be supported by visualizing the organisms in clinical samples using dark ground microscopy or silver impregnation staining.
*   **Culture**: *Leptospira* is an obligate aerobe that requires special semi-synthetic liquid media such as EMJH medium (Ellinghausen-McCullough-Johnson-Harris), Korthof's medium, or Fletcher's medium. Cultures are incubated at 28–30°C for 4–6 weeks. A positive culture exhibits a dense ring of organisms just below the surface of the medium, recognized as Dinger's ring.
*   **Serology**: Genus-specific tests include macroscopic slide agglutination, latex agglutination test, and [[Enzyme-Linked Immunosorbent Assay|ELISA]] for IgM antibodies. The gold standard test for serovar-specific identification is the microscopic agglutination test (MAT). 
*   **Molecular Methods**: Highly sensitive [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) assays targeting 16S or 23S rRNA genes are used for rapid diagnosis. 
*   **Diagnostic Criteria**: Diagnosis often relies on Faine's diagnostic criteria, a WHO-approved guideline that incorporates clinical, epidemiological, and laboratory findings. Nonspecific findings include elevated blood urea nitrogen, serum creatinine, bilirubin, and liver enzymes.

#### Treatment and Prevention
*   **Treatment**: The drugs of choice are [[doxycycline]], penicillin, or [[streptomycin]]. Immediate initiation of antibiotics is crucial to prevent severe complications, as the immune stage of the disease becomes refractory to antibiotic therapy.
*   **Prevention**: Preventive measures include rigorous rodent control, proper waste disposal, and avoiding swimming in potentially contaminated stagnant water. Chemoprophylaxis with doxycycline is highly effective for individuals with anticipated short-term exposures, such as military personnel during training or individuals participating in fresh-water swimming.

#### Mnemonic for Leptospirosis
To easily remember the hallmark signs and facts, use the word **LEPTO**:
*   **L** – **L**iver and **L**ungs (jaundice, elevated enzymes, and pulmonary hemorrhage)
*   **E** – **E**yes (conjunctival suffusion, uveitis)
*   **P** – **P**hasic disease (biphasic: septicemic then immune phase)
*   **T** – **T**enderness of muscles (prominent calf muscle tenderness)
*   **O** – **O**ccupational & **O**utdoors (swineherds, swimming in contaminated water)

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
