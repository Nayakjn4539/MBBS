---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 516
---

# Rotaviral Diarrhoea

#### Etiology and Virology
*   **Agent:** [[Acute Diarrhoeal Diseases|Rotavirus]], which belongs to the family Reoviridae.
*   **Genome:** The viral genome is composed of 10 to 12 segments (specifically noted as 11 segments) of double-stranded RNA (dsRNA).
*   **Morphology:**
    *   These are spherical, nonenveloped, and icosahedral particles.
    *   They possess a sharp-edged triple-shelled capsid.
    *   Under electron microscopy, the virus appears like spokes grouped around the hub of a wheel (wheel-shaped).
*   **Replication:** The virus replicates completely within the [[cytoplasm]] of the host cell. The virions contain all necessary enzymes to synthesize capped and methylated positive-strand RNA transcripts.
*   **Genetics:** Because of its segmented genome, if a single cell is infected with two different rotaviruses, it can result in **genetic reassortment** and the emergence of new viral strains.

> [!warning] Diagram Alert
> ultrastructure of rotavirus showing the triple-shelled capsid and its characteristic wheel-like appearance with spokes

#### Epidemiology and Pathogenesis
*   **Target Population:** It is the most common viral cause of severe gastroenteritis, primarily affecting infants and young children.
*   **Site of Infection:** The virus targets and infects the proximal small bowel.
*   **Disease Mechanism:** It induces a non-inflammatory watery diarrhea. 

#### Clinical Features
*   The illness presents as an acute [[viral gastroenteritis]] characterized by severe watery diarrhea, nausea, vomiting, and abdominal pain.
*   Due to the rapid fluid loss, there is a significant risk of severe dehydration in pediatric patients.
*   **Stool characteristics:** The stool is copious and watery but specifically lacks fecal leukocytes (pus cells), indicating the non-inflammatory nature of the infection.

#### Laboratory Diagnosis
Diagnostic testing focuses on detecting the virus directly from stool specimens rather than relying on clinical presentation alone, which is not sufficiently distinctive.

| Diagnostic Method | Description |
| :--- | :--- |
| **[[Streptococcus pyogenes#Antigen Detection\|Antigen detection]]** | Detection of viral antigens in stool via [[enzyme-linked immunosorbent assay]] (ELISA) or latex agglutination. This is the most routine, rapid, and practical diagnostic method. |
| **Electron microscopy** | Can directly visualize the characteristic wheel-like morphology (triple-shelled capsid), though it is not routinely performed in standard clinical settings. |
| **Viral culture** | Isolation of Rotavirus is difficult. Rolling of tissue cultures may be attempted to enhance replication, but this is rarely used for standard diagnosis. |

#### Treatment and Management
*   There is no specific antiviral therapy available for Rotavirus infections.
*   **Primary Therapy:** Because the condition is self-limiting, prompt fluid and electrolyte replacement is the absolute mainstay of treatment to prevent or correct shock and dehydration.

#### Prevention
*   **Hygiene:** General preventive measures to improve sanitation and personal hygiene are necessary to reduce transmission.
*   **Vaccination:** A live attenuated oral rotavirus vaccine is available and its administration is considered a standard part of routine childhood immunizations.

*Mnemonic to easily remember Rotavirus characteristics:*
**ROTA**
*   **R** - Reoviridae family / **R**NA (double-stranded, 11 segments)
*   **O** - Oral vaccine (Live attenuated)
*   **T** - Triple-shelled capsid (looks like a wheel)
*   **A** - Acute infantile watery diarrhea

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
