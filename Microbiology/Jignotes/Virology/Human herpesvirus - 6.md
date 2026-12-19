---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 198
---

# Human herpesvirus - 6

### Human Herpesvirus-6 (HHV-6)

#### Classification and Morphology
*   **Family:** [[Herpesviridae]]
*   **Subfamily:** Betaherpesvirinae (classified alongside Human cytomegalovirus and Human herpesvirus-7)
*   **Genome:** Linear double-stranded DNA (dsDNA)
*   **Symmetry:** Icosahedral capsid
*   **Envelope:** Present (lipid bilayer derived from the host's nuclear membrane containing virus-specific glycoprotein spikes)
*   **Tegument:** Amorphous proteinaceous material located between the envelope and capsid, containing virus-encoded enzymes and transcription factors.
*   **Genetics:** Exhibits 30–50% genomic sequence homology with Human herpesvirus-7 (HHV-7).

> [!warning] Diagram Alert
> Schematic drawing of a betaherpesvirus showing the inner linear dsDNA, icosahedral nucleocapsid, tegument layer, and outer lipid envelope with glycoprotein spikes.

#### Pathogenesis and Clinical Manifestations
Like all herpesviruses, Human herpesvirus-6 establishes a primary infection, followed by a lifelong latent state with the potential for periodic reactivation. 

**1. Primary Infection in Children**
*   **[[Roseola infantum]]**: Also known as Exanthem subitum or Sixth disease. 
*   **Clinical Presentation:** Characterized by an acute, high fever that lasts for a few days. As the fever rapidly subsides, a characteristic macular or maculopapular skin rash appears.
*   **Complications:** Strongly associated with the development of febrile seizures during early childhood.

**2. Infections in Immunocompromised Hosts**
Reactivation of the latent virus poses a significant threat to patients with compromised cellular immunity.
*   **Post-transplant infection:** Commonly occurs in transplant recipients within the first 3 months post-transplantation. 
*   **Neurological Manifestations:** It is a recognized cause of [[Rabies|encephalitis]] in this highly vulnerable patient population.

**3. Co-infection with HIV**
*   **Role in [[AIDS]] Progression:** In patients suffering from HIV disease, Human herpesvirus-6 can act as a significant co-factor. 
*   **Mechanism:** HHV-6 infection can transactivate transcription from the otherwise silent HIV provirus. This increases HIV replication, accelerates the depletion of CD4+ lymphocytes, and hastens the clinical progression to end-stage AIDS.

#### Summary of Clinical Features
| Patient Population | Clinical Disease/Syndrome | Key Features & Complications |
| :--- | :--- | :--- |
| **Infants and Young Children** | Roseola infantum (Exanthem subitum) | High fever followed abruptly by a rash; high risk of febrile seizures. |
| **Transplant recipients** | Post-transplant infection | Usually occurs within 3 months post-transplant; frequently presents as encephalitis. |
| **HIV-infected patients** | Accelerated AIDS progression | Transactivates the HIV provirus; increases overall HIV replication. |

#### Laboratory Diagnosis
Because the clinical presentation (like the rash of Roseola) can overlap with other viral exanthems, specific laboratory diagnosis is utilized primarily for severe or complicated cases (such as in the immunocompromised).
*   **[[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]):** The most sensitive, specific, and widely used method. It is used to detect and amplify specific viral DNA sequences in clinical specimens (e.g., [[cerebrospinal fluid]] in suspected cases of encephalitis).

#### Treatment
Most primary infections in immunocompetent children are self-limiting and require only supportive therapy (e.g., antipyretics). However, specific antiviral therapy is warranted for severe or reactivated infections in immunocompromised individuals.
*   **Mechanism:** Drugs typically target the viral DNA polymerase to inhibit viral replication.
*   **Antiviral Agents:**
    *   **[[Valganciclovir|Ganciclovir]]**
    *   **[[Cidofovir]]**
    *   **[[Foscarnet]]**

#### Mnemonic for HHV-6
To remember the key facts about HHV-6, remember the **"SIX"** rule:
*   **S**ixth disease (Roseola infantum)
*   **I**mmunocompromised risk (Post-transplant encephalitis and AIDS acceleration)
*   **X**-tremely high fever (precipitates febrile seizures), followed abruptly by a rash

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
