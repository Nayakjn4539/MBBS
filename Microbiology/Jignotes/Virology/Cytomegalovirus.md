---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 197
---


# Cytomegalovirus (HHV-5)

### Classification and Morphology
*   **Family:** [[Herpesviridae]], belonging to the *Betaherpesvirinae* subfamily.
*   **Genome:** Linear double-stranded DNA (dsDNA). It contains 240 kbp of nucleotides, making it the largest genome among all human herpesviruses.
*   **Structure:** Icosahedral capsid surrounded by a host-derived lipid envelope containing viral glycoprotein spikes. 

### Tropism and Pathogenesis
[[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) is strictly species-specific (human CMV does not infect animals) and features a characteristically slow replication cycle.
*   **Cytopathic Effect:** Infection causes massive enlargement of the host cells (cytomegaly) and the formation of characteristic multinucleated giant cells.
*   **Target Cells In Vivo:** Infects the kidney tubule epithelium, [[salivary glands]], respiratory tract epithelium, gastrointestinal tract epithelium, and the central nervous system.
*   **In Vitro Culture:** Replicates exclusively in a human fibroblast cell line.
*   **Latency:** Instead of neural tissues, CMV establishes lifelong latency in nonneural tissues, primarily lymphoreticular cells (such as [[monocytes]] and [[macrophages]]) and glandular tissues (like the kidney). 
*   **Reactivation:** Frequently undergoes periodic reactivation, leading to repeated episodes of asymptomatic virus shedding over prolonged periods.

### Transmission
*   **Body Fluids:** Intimate contact with saliva, tears, urine, semen, vaginal secretions, and breast milk.
*   **Iatrogenic:** Blood transfusions (via infected leukocytes) and organ transplants.
*   **Vertical:** Transplacental (fetus in utero) or perinatal infection during childbirth.

---

### Clinical Manifestations

#### 1. Immunocompetent Hosts
Primary infections in healthy individuals are usually subclinical and asymptomatic. However, when symptomatic, it can present as a mononucleosis syndrome clinically identical to that caused by [[Epstein-Barr virus]] (EBV). 
*   Accounts for ~8% of [[infectious mononucleosis]] cases.
*   Presents with persistent fever, muscle pain, and lymphadenopathy, along with elevated abnormal lymphocytes and liver enzymes.
*   **Key Distinguishing Feature:** Absence of heterophile antibodies (heterophile-negative).

#### 2. Congenital Infections
CMV is the most common cause of intrauterine viral infections and congenital abnormalities in the United States.
*   **Clinical features:** Hepatosplenomegaly, petechial rash, [[jaundice]], [[Congenital Toxoplasmosis|microcephaly]], and chorioretinitis. 

#### 3. Immunosuppressed Transplant Recipients
Transplant patients are highly vulnerable due to CMV present in the transplanted tissue, transfused leukocytes, or reactivation of their own latent virus.
*   Causes severe destruction of gastrointestinal tissue, hepatitis, and [[pneumonia]].
*   CMV pneumonia is a major cause of death in bone marrow transplant recipients.
*   Associated with decreased survival of solid tissue grafts.

#### 4. HIV/AIDS Patients
Invasive opportunistic CMV infections emerge as CD4+ T cells decline and immune competence is compromised. Coinfection with CMV may actively accelerate the pathology of AIDS.
*   **Common presentations:** CMV retinitis (a major cause of blindness), pneumonia, [[Rabies\|encephalitis]], [[Vascular Dementia|dementia]], [[esophagitis]], enterocolitis, and [[gastritis]].

> **Mnemonic for CMV Clinical Features:**
> **C** - **C**ongenital abnormalities, **C**olitis, **C**horioretinitis (in AIDS)
> **M** - **M**ultinucleated giant cells, **M**ononucleosis (heterophile-negative)
> **V** - **V**ision loss, **V**iral pneumonia (transplant patients)

---

### Laboratory Diagnosis

> [!warning] Diagram Alert
> microscopic view showing classic owl eye appearance of cytomegalovirus inclusion bodies

*   **Specimen Collection:** Urine, saliva, throat washings, blood, [[cerebrospinal fluid]] (CSF), and tissue biopsies.
*   **Microscopy and Cytopathology:** 
    *   Demonstrates pathognomonic Owl's eye appearance, characterized by large perinuclear cytoplasmic and intranuclear inclusion bodies within massively enlarged cells.
*   **Virus Isolation (Culture):** 
    *   Specimens are inoculated into a human fibroblast cell line.
    *   Viral growth takes 2 to 3 weeks to show characteristic cytopathic effects (CPE): diffuse rounding, ballooning, and giant cell formation.
*   **Shell Vial Culture:** Used for rapid early growth detection (1 to 2 days). It involves centrifugation of the specimen onto the cell culture, followed by the detection of early CMV antigens using a direct immunofluorescence assay.
*   **Antigen Detection:** Detection of the pp65 antigen directly in serum or leukocytes.
*   **Antibody Detection:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] and rapid tests are utilized for detecting specific IgM and IgG.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) detects viral DNA. Real-time PCR is excellent for quantifying the viral load to monitor treatment response and prognosis.

---

### Treatment and Prevention

Routine treatment is not required for uncomplicated cases but is heavily indicated for immunocompromised patients. 
*   **Important Pharmacologic Note:** [[Acyclovir]] is ineffective against CMV because the virus lacks its own thymidine kinase, which is required to activate the drug.

| Drug Class / Agent | Indication / Mechanism of Action |
| :--- | :--- |
| **[[Valganciclovir\|Ganciclovir]]** | Drug of choice for invasive infections in transplant and AIDS patients. A guanine analog phosphorylated by a virus-coded protein kinase (acts as a DNA polymerase inhibitor). |
| **[[Valganciclovir]]** | Oral prodrug of Ganciclovir, used for systemic treatment and prophylaxis. |
| **[[Cidofovir]]** | Deoxycytidine analog used specifically for ganciclovir-resistant mutants. |
| **[[Foscarnet]]** | Phosphonoformic acid. Alternate treatment for resistant strains. |
| **Fomivirsen** | Inhibits the mRNA of CMV. |
| **Intraocular Implant** | Ganciclovir-impregnated implant placed directly into the eye to treat CMV retinitis while avoiding systemic toxicity. |

**Prevention:**
*   No active vaccine is currently available.
*   Prophylactic/preemptive therapy with antivirals or anti-HCMV immunoglobulin is heavily recommended following organ transplants.
*   Screening blood and tissue donors for CMV antibodies.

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
