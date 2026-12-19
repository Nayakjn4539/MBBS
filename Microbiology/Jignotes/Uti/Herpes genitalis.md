---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 599
---

### Herpes Genitalis

**Herpes genitalis** is a highly contagious sexually transmitted infection primarily characterized by painful vesiculo-ulcerative lesions on the genital mucosa. 

#### Etiology and Agent Characteristics
*   **Primary Agent:** Herpes simplex virus type 2 (HSV-2).
*   **Secondary Agent:** Herpes simplex virus type 1 (HSV-1) can also cause genital lesions, though it is more classically associated with oropharyngeal lesions (cold sores).
*   **Family:** [[Herpesviridae]] (Subfamily: Alphaherpesvirinae).
*   **Viral Structure:** 
    *   Linear double-stranded DNA genome.
    *   Icosahedral capsid surrounded by a proteinaceous tegument and an outer lipid envelope containing glycoprotein spikes.

#### Transmission
*   **Sexual Contact:** Direct contact with virus-containing genital secretions or active mucosal lesions.
*   **Vertical Transmission:** Infection of the newborn during passage through an infected birth canal. 
*   *Note:* The majority of infections are asymptomatic, meaning transmission frequently occurs through asymptomatic shedding of the virus.

#### Pathogenesis
The lifecycle and disease progression involve both an active lytic phase and a lifelong latent phase.
1.  **Primary Infection:** The virus infects and multiplies in the [[Simple diffusion|epithelial cells]] of the mucosal surface. This causes focal damage and the formation of vesicles or shallow ulcers.
2.  **Immune Response:** Cytotoxic T lymphocytes recognize viral antigens and kill infected cells, helping to localize the initial epithelial infection.
3.  **Latency:** Infectious virions enter local sensory neurons and travel via retrograde axonal flow to the regional sensory ganglia (primarily the sacral ganglia or lumbar ganglia for HSV-2). Here, the virus establishes a lifelong latent infection.
4.  **Reactivation:** Triggers such as [[fever]], hormonal changes, or physical trauma to the neurons induce viral replication. The newly synthesized virus travels anterograde down the axon to the mucosal surface, causing recurrent symptomatic lesions or asymptomatic viral shedding.

> [!warning] Diagram Alert
> pathogenesis and neuronal latency of herpes simplex virus type 2

#### Clinical Manifestations

**1. Primary Genital Herpes**
*   **Local Symptoms:** Extremely painful, multiple vesiculo-ulcerative lesions on the [[vulva]], cervix, and [[vagina]] in females, or on the penis in males. 
*   **Systemic Symptoms:** Often accompanied by fever, malaise, myalgia, and moderate inguinal lymphadenopathy (swollen, but not forming a true bubo).
*   *Asymptomatic presentations:* A large percentage of primary infections go unnoticed but remain fully communicable.

**2. Recurrent Genital Herpes**
*   Arises from reactivation of the latent virus in the sacral ganglia.
*   Often preceded by a prodrome of localized pain, tingling, or burning.
*   Lesions are typically milder, fewer in number, and heal faster than primary lesions. Systemic symptoms are usually absent.

**3. Neonatal Herpes**
*   Contracted by the infant during delivery from an infected mother.
*   Because neonates lack protective maternal antibodies, it can lead to a severe, disseminated infection often involving the [[central nervous system]] (e.g., [[Rabies|encephalitis]]).
*   Carries a high mortality rate and significant risk of permanent neurologic sequelae if untreated.

#### Differential Diagnosis of Genital Ulcers
| Disease | Causative Agent | Characteristics of Ulcer | Lymphadenopathy |
| :--- | :--- | :--- | :--- |
| **Herpes Genitalis** | Herpes simplex virus type 2 | Multiple, painful vesicles and shallow ulcers | Moderate swelling, painful |
| **Syphilis** (Primary) | [[Treponema pallidum]] | Single, hard, painless ulcer (chancre) | Painless |
| **Chancroid** | [[Haemophilus ducreyi]] | Multiple, soft, painful ulcers | Painful, suppurative (bubo) |
| **Donovanosis** | [[Granuloma Inguinale\|Klebsiella granulomatis]] | Beefy red, painless, bleeding ulcer | Pseudobuboes may occur |

#### Laboratory Diagnosis
The diagnosis of Herpes genitalis is often made clinically, but laboratory confirmation is critical.
*   **Direct Microscopy (Tzanck Smear):** Scrapings from the base of a freshly unroofed vesicle are stained with Giemsa stain or Wright stain. The presence of multinucleated giant cells (Tzanck cells) and intranuclear Cowdry type A bodies is highly suggestive of herpesvirus infection.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) for detecting viral DNA in vesicle fluid or [[cerebrospinal fluid]] is the most sensitive and specific diagnostic method.
*   **Antigen Detection:** Direct immunofluorescence (DIF) assays can detect viral antigens directly in clinical specimens using fluorescently tagged [[monoclonal antibodies]].
*   **Viral Culture:** Inoculation of specimen into tissue cultures (e.g., Vero cells or human embryonic kidney cells). Viral growth is identified by characteristic cytopathic effects such as cellular ballooning and syncytia formation.
*   **Serology:** [[Enzyme-linked immunosorbent assay]] (ELISA) to detect type-specific IgM antibodies and IgG antibodies. Useful for establishing past exposure rather than acute diagnosis.

#### Treatment
Antiviral drugs do not eradicate the latent virus but significantly reduce the severity of symptoms, shorten healing time, and suppress viral shedding.
*   **Drug of Choice:** [[Acyclovir]]. It is a nucleoside analog that requires activation (phosphorylation) by the viral enzyme thymidine kinase, ensuring it selectively inhibits viral DNA polymerase in infected cells.
*   **Alternative Drugs:** [[Famciclovir]] and [[Valacyclovir]] (prodrugs with better oral bioavailability).
*   **Prophylaxis:** Continuous suppressive antiviral therapy can be used in patients with highly frequent or severe recurrences. Delivery by [[Cesarean section]] is recommended for pregnant women with active lesions to prevent [[Genital Herpes#Neonatal Herpes|neonatal herpes]].

#### Mnemonic for Herpes Genitalis 
**HSV-2**
*   **H**ighly contagious & hides in ganglia
*   **S**acral ganglia latency
*   **V**esicles (multiple, painful)
*   **2** represents Type 2 (below the waist)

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
