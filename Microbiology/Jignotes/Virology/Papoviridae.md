---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 202
---

# Papoviridae

# Family Papovaviridae

### General Characteristics

The family `Papovaviridae` consists of a group of relatively simple, non-enveloped DNA viruses. The name of the family is an acronym derived from the major groups of viruses it historically encompasses: **Pa**pillomavirus, **Po**lyomavirus, and **Va**cuolating agent (SV40).

| Feature              | Description                       |
| :------------------- | :-------------------------------- |
| **Genome**           | Double-stranded, circular [[DNA]] |
| **Symmetry**         | Icosahedral symmetry             |
| **Envelope**         | Absent (Naked viruses)            |
| **Size**             | 45–55 nm                          |
| **Replication Site** | Host cell nucleus                |

### Classification

Based on differences in genome complexity and the regulation of gene expression, the `Papovaviridae` family is divided into two distinct subfamilies:

1.  **Papillomavirinae**
2.  **Polyomavirinae**

> [!warning] Diagram Alert
> flowchart showing the classification of Papovaviridae into Papillomavirinae and Polyomavirinae and their respective clinical diseases

---

## Subfamily: Papillomavirinae

This subfamily contains the [[Human Papilloma Virus|Human papillomavirus]] (HPV), which exhibits strict tissue and cell specificity by exclusively infecting the surface epithelia of skin and mucous membranes.

### Pathogenesis and Epidemiology

- **Transmission:** Requires direct skin-to-skin contact with infected individuals or exposure to contaminated surfaces (fomites).
- **Diversity:** Over 150 types of `Human papillomavirus` are recognized based on variations in their DNA sequences.
- **Oncogenic Potential:** HPVs induce hyperplastic epithelial lesions. Certain types carry a high risk of integrating into the host genome and progressing to malignancy, while others are strictly associated with benign lesions.

### Clinical Manifestations of HPV

The clinical syndromes produced by HPV are closely tied to the specific virus type:

- **Benign Warts:** Common warts, flat warts, and `plantar warts are benign lesions of the cutaneous (keratinizing) epithelium.
- **Genital Warts:** Also known as [[condyloma acuminata]], this is a common sexually transmitted disease primarily involving the mucosal (squamous) epithelium.
- **Laryngeal Papillomas:** The most common benign epithelial tumors of the larynx.
- **Malignancies:**
  - **Cervical carcinoma**: High-risk types (specifically HPV types 16 and 18) are strongly associated with cervical and other anogenital malignancies.
  - **Epidermodysplasia verruciformis**: In individuals with a genetic predisposition, specific HPV types cause multiple cutaneous warts that spread widely without regressing, which frequently give rise to `squamous cell carcinomas.

### Prevention

- A highly effective [[HPV vaccine]] is available to protect against the high-risk serotypes most commonly responsible for cervical cancer and genital warts.

---

## Subfamily: Polyomavirinae

The term "Polyoma" translates to "many tumors" (poly = many; oma = tumor), reflecting the capacity of these viruses to transform normal cells and induce tumors in species other than their natural hosts.

### Important Human Pathogens

Three human polyomaviruses have been identified:

1.  **BK virus** (BKV)
2.  **JC virus** (JCV)
3.  **Merkel cell polyomavirus** (MCV)
    _(Note: A simian virus, `Simian vacuolating virus 40 or SV40, also belongs to this group)._

> **Mnemonic to remember Polyomavirus pathology:**
>
> - **BKV** causes **B**ad **K**idneys (Hemorrhagic cystitis/nephropathy).
> - **JCV** causes **J**unk **C**erebrum (Progressive multifocal leukoencephalopathy).

### Pathogenesis and Epidemiology

- **Transmission:** BKV and JCV are believed to be transmitted by respiratory droplets and possibly through contact with infected urine.
- **Primary Infection:** Infection typically occurs asymptomatically during childhood, leading to high seroprevalence (70–80% of adults possess specific antibodies).
- **Latency:** After entering via the respiratory tract, the viruses spread to the kidneys, where they persist in a latent, inactive state in the tubular epithelium of healthy individuals.
- **Reactivation:** Active, destructive infection occurs almost exclusively in immunocompromised states, such as in patients with Acquired Immune Deficiency Syndrome (AIDS) or those receiving immunosuppressive therapy following organ transplantation.

### Clinical Syndromes

| Virus                              | Associated Disease                                   | Key Pathological Features                                                                                                                                                                                                                     | Target Patient Population                                          |
| :--------------------------------- | :--------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------- |
| **JC Virus** (JCV)                 | [[Progressive multifocal leukoencephalopathy]] (PML) | Reactivated virus crosses the blood-brain barrier and causes cytocidal infection of `oligodendrocytes, leading to fatal demyelination of cerebral white matter. Causes rapid decline in mental capacity, speech, and sensory/motor functions. | Immunocompromised (especially AIDS patients).                      |
| **BK Virus** (BKV)                 | `Hemorrhagic cystitis                                | Viral replication causes inflammation and bleeding in the bladder. Readily found in the urine of infected patients.                                                                                                                           | Immunocompromised patients (e.g., organ transplant recipients).    |
| **Merkel cell polyomavirus** (MCV) | [[Merkel cell carcinoma]]                            | Associated with a rare, highly aggressive form of skin cancer.                                                                                                                                                                                | Older individuals, AIDS patients, and organ transplant recipients. |

### Diagnosis and Treatment

- **Laboratory Diagnosis:** Because latent infection is virtually universal, detecting antibodies via serology is not diagnostically useful for acute infections. The most sensitive and specific diagnostic method is the detection of viral DNA via `DNA hybridization or [[Molecular Diagnostics|Polymerase chain reaction]] (PCR). This is done using urine for BKV, brain tissue/CSF for JCV, and tumor biopsies for MCV.
- **Treatment:** There are currently no specific or successful antiviral therapies available for polyomavirus infections. Management primarily revolves around addressing the underlying immunodeficiency.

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
