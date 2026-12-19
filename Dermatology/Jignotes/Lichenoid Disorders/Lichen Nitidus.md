---
status: pending
tags: []
subject: Dermatology
topic: Lichenoid Disorders
up: 33
---

# Lichen Nitidus

Lichen nitidus is a chronic inflammatory disease of unknown etiology that primarily affects children and young adults. It is characterized by distinctive clinical and histopathological features that differentiate it from other papulosquamous disorders. 

#### Clinical Features

*   **Morphology:** The classic lesions present as minute, shiny, flat-topped, pale or flesh-colored papules. They are exquisitely discrete, uniform in size, and rarely exceed 1 to 2 mm in diameter.
*   **Symptoms:** The condition is predominantly asymptomatic. Pruritus is usually minimal or entirely absent, though it can become more prominent in generalized cases.
*   **Distribution:** The lesions tend to remain localized and favor specific sites, notably the penile shaft, lower abdomen, inner surface of the thighs, flexor aspects of the wrists, and the dorsal hands and forearms. Facial involvement, including the forehead, is also observed.
*   **Koebner Phenomenon:** Linear arrays of papules frequently develop along lines of trauma, particularly on the penis, forearms, and dorsal hands.
*   **Variants:** While typically uniform, unusual variants exist, including vesicular, hemorrhagic, linear, purpuric, and spinous follicular forms. If the palms and soles are involved, the condition may manifest as diffuse hyperkeratotic plaques, sometimes containing a central keratotic plug within the papules. Over time, grouped papules may coalesce into finely scaly, erythematous plaques with yellowish, brownish, or violaceous tints.

#### Histopathology

> [!warning] Diagram Alert
> Histopathology of Lichen Nitidus demonstrating the classic "claw clutching a ball" appearance with an expanded dermal papilla and elongated rete ridges

The microscopic examination of lichen nitidus is highly specific and yields diagnostic findings:
*   **"Claw Clutching a Ball" Sign:** The epidermal rete ridges on either side of an affected dermal papilla elongate and curve inward, forming a claw-like collarette that appears to grasp the inflammatory infiltrate.
*   **Dermal Infiltrate:** The dermal papillae are significantly widened and packed with a dense, localized infiltrate consisting primarily of [[lymphocytes]], histiocytes, and melanophages. Multinucleate giant cells are often present, giving the infiltrate a distinctly granulomatous appearance. 
*   **Cell Markers:** The cellular collections show an accumulation of CD68+ histiocytes alongside S-100+ and CD1a+ [[Langerhans Cell Histiocytosis|Langerhans cells]].
*   **Epidermal Changes:** The overlying [[epidermis]] is visibly attenuated. Key features include parakeratosis, an absent or markedly thinned [[granular layer]], and prominent vacuolar alteration (hydropic degeneration) of the basal cell layer. 

#### Systemic Associations

While lichen nitidus is clinically and histologically distinct from [[lichen planus]], the two conditions have been reported to occur sequentially or simultaneously in some patients, suggesting a shared pathogenic mechanism. 
*   Both conditions have been documented secondary to hepatitis B immunization and during treatment with [[Interferons|interferon-alpha]] for hepatitis. 
*   Lichen nitidus has also been observed in association with granulomatous conditions such as [[Crohn's disease]].
*   Generalized lichen nitidus has been reported in children with Niemann-Pick disease type B.

#### Differential Diagnosis

Differentiating lichen nitidus from other dermatoses, especially lichen planus and lichen scrofulosorum, is a common clinical requirement. 

**Table: Differentiation Between Lichen Planus and Lichen Nitidus**

| Feature | Lichen Planus | Lichen Nitidus |
| :--- | :--- | :--- |
| **Color** | Violaceous / Purple | Flesh-colored / Pale |
| **Morphology** | Flat-topped papules that enlarge into plaques | Minute, shiny papules that remain tiny |
| **Surface Features** | Wickham's striae present | Wickham's striae absent |
| **Symptoms** | Highly pruritic | Usually asymptomatic |
| **Infiltrate Pattern** | Band-like lichenoid infiltrate | Focal granulomatous infiltrate in papillae |
| **Epidermis** | Hypergranulosis and hyperkeratosis | Absent granular layer and parakeratosis |
| **Basal Layer** | Hydropic degeneration is conspicuous | Hydropic degeneration is present |

*Note: Data derived from source.*

Additionally, lichen scrofulosorum (a tuberculid) may present with asymptomatic grouped papules in children, but these are typically localized to the trunk and feature perifollicular non-caseating granulomas rather than the classic dermal papilla expansion seen in lichen nitidus. 

#### Mnemonic for Lichen Nitidus

**C-L-A-W** (Recalling the hallmark histological "Claw clutching a ball" sign):
*   **C**hildren and young adults are primarily affected.
*   **L**ocalized often to the penis, abdomen, and forearms.
*   **A**symptomatic (usually lacks the severe itch of Lichen Planus).
*   **W**hite/flesh-colored, shiny, uniform papules.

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
