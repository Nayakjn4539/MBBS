---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 226
---

# Leptospirosis

#### Etiology and Epidemiology
Leptospirosis is an acute, generalized febrile zoonotic infection caused by the aerobic spirochete **[[Leptospira]]**. It presents with a wide clinical spectrum, ranging from a subclinical or mild flu-like illness to severe, life-threatening multiorgan dysfunction. 

*   **Pathogen:** Leptospira (contains more than 200 pathogenic serovars).
*   **Reservoir:** Humans are accidental hosts. The principal reservoirs are rats, dogs, cattle, and pigs. Infected animals excrete the spirochetes in their urine, contaminating the soil and surface water.
*   **Portal of Entry:** The organism typically enters the human body through conjunctiva, cuts/abrasions in the skin, or intact skin following prolonged immersion in contaminated water. 
*   **High-Risk Settings:** Warm and humid climates. Epidemics frequently occur during the monsoon and post-monsoon periods, or following floods and hurricanes. Individuals at risk include swimmers, veterinarians, agricultural workers, and rodent control workers.

#### Pathogenesis
Following entry through the skin or mucous membranes, the spirochetes gain access to the bloodstream, leading to generalized dissemination. 
*   The primary pathological hallmark of the disease is damage to the endothelial lining of small blood vessels (diffuse [[vasculitis]]).
*   The organisms eventually lodge in various organs, most notably the liver, kidneys, and the [[central nervous system]] (CNS), where they can persist for an extended period.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis and biphasic clinical course of Leptospirosis from the initial inoculation to the Septicemic phase and subsequent Immune phase

#### Clinical Features
The incubation period is typically 7 to 12 days. The classical presentation of Leptospirosis is a biphasic illness:

**1. Septicemic Phase (First Week)**
This phase lasts 2 to 7 days and is characterized by the invasion of the bloodstream. 
*   High-grade [[fever]] with chills and rigors.
*   Severe headache and marked myalgia (classically affecting the calves and lumbar region).
*   [[Vomiting]] and gastrointestinal distress.
*   Conjunctival suffusion (red eyes without purulent exudate) – a highly characteristic sign.
*   Transient maculopapular rash.
*   Lymphadenopathy and mild [[Chronic Liver Disease|hepatosplenomegaly]].

**2. Immune Phase (Second Week onwards)**
Following a brief asymptomatic period where the fever subsides, there is a recrudescence of fever. This phase coincides with the appearance of circulating antibodies and the disappearance of the organism from the blood, although it remains lodged in solid organs.
*   **Neurological involvement:** Aseptic meningitis, [[Acute Bacterial Meningitis|meningoencephalitis]], and [[Inherited Peripheral Neuropathy|peripheral neuropathy]].
*   **Weil's disease (Severe Leptospirosis):** A severe, potentially fatal manifestation that occurs in the immune phase. 
    *   **Hepatic dysfunction:** Severe [[jaundice]] with marked elevation of liver enzymes.
    *   **Renal dysfunction:** [[Acute kidney injury]] (AKI), characterized by abnormal urinalysis, oliguria, and azotemia.
    *   **Cardiopulmonary involvement:** [[Myocarditis]], pulmonary hemorrhage, and circulatory collapse (shock).
    *   **Hemorrhagic manifestations:** Due to endothelial damage, patients may develop petechiae, epistaxis, or severe gastrointestinal bleeding.

*Mnemonic for Weil's Disease complications:* **JAMH**
*   **J**aundice
*   **A**cute Kidney Injury
*   **M**yocarditis
*   **H**emorrhage

#### Investigations
**Routine Investigations:**
*   **Complete blood count (CBC):** May show [[leukocytosis]] (or sometimes leukopenia), and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **[[Liver function tests]] (LFT):** Elevated [[Bilirubin|serum bilirubin]], [[Alanine transaminase|transaminases]] (SGPT/SGOT), and [[alkaline phosphatase]].
*   **[[Renal function tests]] (RFT):** Elevated blood urea and serum creatinine in cases of renal impairment.
*   **Urinalysis:** May reveal [[proteinuria]], [[hematuria]], and casts.

**Specific/Microbiological Investigations:**
*   **Dark-field microscopy:** Can demonstrate the spirochetes in blood during the first 10 days, and in fresh urine during the second week of infection.
*   **Antibody detection:**
    *   **Microscopic agglutination test (MAT):** The gold standard serological test. It becomes positive after 10 days of onset and titers peak at 3-4 weeks.
    *   **IgM ELISA:** Highly sensitive, widely used, and becomes positive early in the disease course. 
    *   **Macroscopic agglutination test** (Slide agglutination).
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Can detect leptospiral DNA in blood, urine, or CSF early in the illness.

#### Treatment
Prompt initiation of treatment prevents progression to the severe immune phase.

**1. Supportive Care**
*   Aggressive management of fluids and electrolytes.
*   Management of [[shock]] and fever (using [[paracetamol]]).
*   [[Dialysis]] may be required for severe Acute kidney injury.

**2. Antimicrobial Therapy**
*   **Drug of Choice:** [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]]. 
    *   Intravenous crystalline penicillin (6–8 million units/m² per day in 4 divided doses) is given for 7 days in severe cases.
*   **Alternatives (for penicillin-allergic patients or milder cases):**
    *   [[Erythromycin]], [[Amoxicillin]], or [[Ciprofloxacin]].
    *   [[Doxycycline]] (can be used in children > 8 years of age, or safely given in any age for severe rickettsial/leptospiral overlap suspects, depending on regional guidelines).

#### Prevention
*   **Environmental control:** Strict rodent control and appropriate water sanitation.
*   **Personal protection:** Wearing protective clothing and footwear for susceptible populations (e.g., agricultural workers, individuals walking in floodwaters).
*   **Chemoprophylaxis:** In high-risk exposure scenarios, a weekly dosing of Doxycycline can provide pre-exposure prophylaxis.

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
