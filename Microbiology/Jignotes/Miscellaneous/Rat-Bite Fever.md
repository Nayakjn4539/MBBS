---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 643
---

# Rat-Bite Fever

### Overview of Rat-Bite Fever

Rat-Bite Fever is an acute, systemic infectious disease primarily transmitted to humans through the bite or scratch of an infected rat. It is characterized by a triad of septic fever, petechial rashes, and very painful polyarthritis with frequent relapses.

The disease is caused by two distinct bacterial pathogens, leading to two variants of the infection:
1.  **Streptobacillary rat-bite fever**: Caused by Streptobacillus moniliformis.
2.  **Spirillary rat-bite fever** (also known as Sodoku): Caused by Spirillum minus.

> [!warning] Diagram Alert
> flowchart showing the transmission of rat-bite fever from rodent vectors, differentiating the clinical progression and laboratory diagnostic steps for both Streptobacillus moniliformis and Spirillum minus

---

### 1. Streptobacillary Rat-Bite Fever

**Etiological Agent:** Streptobacillus moniliformis

#### Clinical Features
*   **Incubation Period:** Relatively short (usually less than a week).
*   **Presentation:** Characterized by acute septic fever, petechial rashes, and highly painful polyarthritis. Relapses are common if left untreated.

#### Laboratory Diagnosis
*   **Specimens Collected:** [[Blood]], joint fluid (synovial fluid), or pus.
*   **Direct Microscopy:** 
    *   [[Staining techniques - Gram staining#Gram Staining|Gram staining]] reveals Gram-negative, highly pleomorphic, non-motile organisms. 
    *   They form irregular chains of [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] with beaded or fusiform swellings that readily develop into [[L-forms]] (cell-wall deficient forms).
*   **Culture:**
    *   Requires enriched artificial media containing serum protein, egg yolk, or [[starch]].
    *   Grows best aerobically at 37°C.
    *   L-forms are frequently formed in fresh solid cultures but revert back to typical streptobacilli when subcultured in liquid media.
*   **Other Methods:** Mouse inoculation and serum agglutination tests (all strains of *S. moniliformis* appear to be antigenically identical).

---

### 2. Spirillary Rat-Bite Fever (Sodoku)

**Etiological Agent:** Spirillum minus
*First observed in a rat by Carter (1888) in India, but the disease is notably called Sodoku in Japan.*

#### Clinical Features
*   **Incubation Period:** Longer incubation period, typically ranging from 1 to 4 weeks.
*   **Presentation:** Clinical features heavily resemble the streptobacillary form (fever, rash), but a distinguishing clinical hallmark is the presence of prominent enlarged lymph nodes (regional lymphadenopathy).

#### Laboratory Diagnosis
*   **Microscopy:**
    *   Very small (3–5 µm), rigid, spirally coiled bacilli.
    *   Highly motile with 1–7 amphitrichous flagella.
    *   Poorly visible with Gram stain. Best visualized using Giemsa stain, Fontana stain (silver impregnation), or dark field microscopy.
*   **Culture:** 
    *   Cannot be cultured in artificial culture media.
*   **Animal Inoculation:**
    *   Diagnosis relies on isolating the organism by injecting material from enlarged lymph nodes or blood into guinea pigs or mice.

---

### Comparison of Rat-Bite Fever Agents

| Feature | Streptobacillus moniliformis | Spirillum minus |
| :--- | :--- | :--- |
| **Disease Name** | Streptobacillary rat-bite fever | Spirillary rat-bite fever (Sodoku) |
| **Incubation Period** | Shorter (< 1 week) | Longer (1–4 weeks) |
| **Key Clinical Signs** | Painful polyarthritis, rash, fever | Enlarged [[lymph nodes]], rash, fever |
| **Morphology** | Pleomorphic Gram-negative bacilli, chains, L-forms | Rigid, spirally coiled bacilli |
| **Motility** | Non-motile | Actively motile (amphitrichous flagella) |
| **Artificial Media Growth**| Yes (Requires serum/egg yolk) | No |
| **Microscopy Method** | Gram stain | Dark field microscopy, Giemsa stain |

---

### Treatment

*   **Drug of Choice:** [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] is highly effective for both forms of Rat-Bite Fever.
*   **Alternative Drugs:** For patients allergic to penicillin, alternatives include [[Streptomycin]], [[Antibacterials that Cause misreading of m-RNA|Tetracycline]], [[Doxycycline]], or [[Cephalosporin]].
*   *Note:* Penicillin resistance is extremely rare, though it has been occasionally reported for *S. moniliformis*.

---

### Mnemonics for Easy Recall

**To remember the differences between the two agents:**

*   **S**treptobacillus **M**oniliformis = **S**hort incubation, **M**edia cultivable (grows on artificial media), **M**usculoskeletal pain (polyarthritis).
*   **S**pirillum **M**inus = **S**odoku, **S**piral & Swollen nodes, **M**otile, **M**ice inoculation required (cannot culture).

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
