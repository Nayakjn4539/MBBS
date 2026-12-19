---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 194
---

# Herpes Simplex virus - 2

### Classification and Morphology

Herpes Simplex virus type 2 (HSV-2) is a medically significant viral pathogen belonging to the family [[Herpesviridae]] and the subfamily Alphaherpesvirinae. 

*   **Viral Genome**: It possesses a linear double-stranded DNA core. 
*   **Structure**: The DNA is surrounded by an icosahedral capsid made up of 162 capsomeres.
*   **Envelope**: The nucleocapsid is enclosed within a lipid envelope derived from the host cell's nuclear membrane. Glycoprotein spikes project from the envelope, assisting in attachment and fusion.
*   **Tegument**: An amorphous layer called the tegument sits between the capsid and envelope, containing virus-coded enzymes and transcription factors required for the initiation of the infectious cycle.

### Pathogenesis and Latency

HSV-2 shares approximately 50% sequence homology with Herpes Simplex virus type 1 (HSV-1) but differs significantly in its epidemiology, preferred sites of infection, and latency.

*   **Transmission**: Predominantly via the sexual route (direct contact with virus-containing genital secretions or mucosal lesions) and the vertical route (infection of the newborn during passage through the birth canal).
*   **Primary Infection**: The virus initially multiplies in the nuclei of [[Simple diffusion|epithelial cells]] of the mucosal surface. This causes cytocidal (lytic) damage, resulting in the formation of vesicles or shallow ulcers.
*   **Spread and Latency**: In immunocompetent individuals, the epithelial infection remains localized. However, infectious virions enter local sensory nerve endings and travel via retrograde axonal flow to the sacral ganglia. 
*   **Latent State**: Within the sacral ganglia, the virus establishes a lifelong latent infection. During latency, the virus exists in a non-replicating state, maintained only by the transcription of [[micro-RNA]] (latency-associated viral genes) which prevents host cell death.
*   **Reactivation**: Triggers such as fever, stress, or hormonal changes induce viral replication. The virus travels back down the sensory nerve to the skin or mucosa to cause recurrent lesions. Reactivation of HSV-2 occurs with much greater frequency (e.g., monthly) compared to HSV-1 and often presents as asymptomatic viral shedding.

> [!warning] Diagram Alert
> schematic representation of hsv-2 pathogenesis showing initial infection of genital epithelium, retrograde transport up sensory neurons, and establishment of latency in the sacral ganglia

### Clinical Manifestations

#### 1. Primary Genital Herpes
The majority of primary infections are asymptomatic. When symptomatic, they present as:
*   Painful, itching vesiculo-ulcerative lesions on the [[vulva]], cervix, and [[vagina]] in females, or the penis in males.
*   Systemic symptoms such as fever, malaise, myalgias, and bilateral inguinal lymphadenopathy.
*   Symptoms are generally more severe than recurrent episodes.

#### 2. Recurrent Genital Herpes
*   Caused by the reactivation of the latent virus from the sacral ganglia.
*   Often milder and shorter in duration than the primary episode due to the presence of circulating anti-HSV antibodies.
*   Frequently characterized by asymptomatic shedding, which poses a high risk for sexual transmission.

#### 3. Neonatal Herpes
*   Contracted by the infant during delivery through an infected birth canal.
*   Untreated infections lead to a disseminated disease often involving the [[central nervous system]] (CNS) and carrying a high mortality rate.
*   *Note:* The risk of transmission to the newborn is significantly lower if the mother is experiencing a *recurrent* infection rather than a *primary* infection during delivery, due to lower viral shedding and the protective effect of maternal IgG antibodies.

### Differences Between HSV-1 and HSV-2

| Feature | Herpes Simplex virus type 1 | Herpes Simplex virus type 2 |
| :--- | :--- | :--- |
| **Primary Mode of Transmission** | Oropharyngeal contact / saliva | Sexual contact / Vertical transmission |
| **Site of Latency** | Trigeminal ganglia | Sacral ganglia |
| **Primary Lesion Location** | Above the waist (oral, facial, ocular) | Below the waist (anogenital) |
| **Common Clinical Syndromes** | Gingivostomatitis, Herpes labialis, Keratoconjunctivitis | [[Genital herpes]], [[Genital Herpes#Neonatal Herpes\|Neonatal herpes]] |

*Mnemonic for HSV-2 characteristics:* **"GENITAL"**
*   **G**enital ulcers (painful)
*   **E**nveloped virus
*   **N**eonatal herpes risk
*   **I**cosahedral capsid
*   **T**zanck smear for diagnosis
*   **A**cyclovir is the treatment
*   **L**atency in sacral ganglia

### Laboratory Diagnosis

Diagnosing HSV-2 relies heavily on direct detection methods due to the importance of rapid therapeutic intervention, especially in neonates or disseminated cases.

*   **Cytopathology (Tzanck Smear)**: Scrapings taken from the base of the vesicle are stained with Wright's or Giemsa stain. The hallmark findings are multinucleated giant cells (Tzanck cells) and intranuclear Cowdry type A inclusion bodies (also known as Lipschultz bodies).
*   **Direct Antigen Detection**: Direct immunofluorescence (Direct-IF) utilizing species-specific [[monoclonal antibodies]] on clinical specimens provides rapid differentiation between HSV-1 and HSV-2.
*   **Molecular Diagnosis**: [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) for viral DNA is the gold standard, especially for diagnosing herpes encephalitis using [[cerebrospinal fluid]] (CSF) or for confirming neonatal herpes.
*   **Viral Isolation**: Tissue culture utilizing human fibroblast cell lines. Viral growth induces a characteristic cytopathic effect featuring ballooning and diffuse rounding of infected cells.
*   **Serology**: [[Enzyme-linked immunosorbent assay]] (ELISA) is used to detect HSV-specific IgM antibodies (indicating acute infection) or IgG antibodies (indicating past exposure).

### Treatment and Prevention

While latent infections cannot be eradicated, active viral replication can be suppressed using specific antiviral agents.

*   **First-line Agents**: [[Acyclovir]] (Acycloguanosine) is the drug of choice. It is a prodrug selectively activated by the viral thymidine kinase, which converts it into an active inhibitor of the viral DNA polymerase.
*   **Alternative Agents**: [[Famciclovir]] and [[Valacyclovir]] (which offer better oral bioavailability) can also be used.
*   **Resistant Strains**: Strains with altered or deficient thymidine kinase exhibit acyclovir resistance. For these strains, [[Foscarnet]] or [[Cidofovir]] is the preferred treatment as they directly inhibit the viral DNA polymerase without requiring thymidine kinase activation.
*   **Prevention**: Barrier precautions (condom use) reduce transmission. Pregnant women with active primary genital lesions near the time of delivery typically undergo [[cesarean section]] to prevent neonatal herpes.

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
