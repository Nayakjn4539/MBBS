---
status: pending
tags: []
subject: Dermatology
topic: Papulosquamous Disorders
up: 29
---

# Pityriasis Rosea

### Definition and Etiology
Pityriasis rosea is an acute, self-limiting papulosquamous eruption that predominantly affects adolescents and young adults. 
*   **Pathogen:** The exact etiology is heavily linked to a viral origin, specifically reactivation of Human Herpesvirus 7 (HHV-7). 
*   **Duration:** The disease typically runs its course and resolves spontaneously in 6 to 8 weeks.

### Clinical Features

#### 1. The Herald Patch (Mother Patch)
*   The initial lesion is the diagnostic hallmark of the disease, known as the herald patch or mother patch.
*   It presents as a 2 to 6 cm round, erythematous, scaly plaque.
*   While classic, it may be absent in a small percentage of patients.

#### 2. Secondary Eruptions
*   Appears a few days to a week after the herald patch.
*   **Morphology:** Multiple, oval-shaped, 1 to 2 cm erythematous macules and papules with a crinkly surface. 
*   **Scaling Pattern:** Exhibits a characteristic collarette of scales (scales attached at the periphery and loose towards the center). 
*   **Hanging Curtain Sign:** Folding of the scales occurs along the line of stretching, which resembles a hanging curtain.

#### 3. Distribution and Arrangement
*   **Location:** Lesions are primarily distributed over the trunk and proximal extremities. The face, hands, and feet are usually spared.
*   **Orientation:** The long axes of the oval lesions are oriented along the lines of Langer (cleavage planes), running parallel to the ribs.
*   **Pattern:** This specific orientation over the back gives rise to the classic inverted Christmas tree pattern.
*   **Progression:** Lesions continue to appear for 7 to 10 days and generally disappear completely within 6 to 8 weeks.

> [!warning] Diagram Alert
> illustration showing the herald patch on the trunk and the smaller secondary lesions following langer lines in a christmas tree pattern

### Clinical Variants
While the classic presentation is most common, several atypical variants can occur:
*   **Inverse pityriasis rosea:** Lesions involve flexural areas rather than the typical trunk distribution.
*   **Papular eruptions:** More common in young children. Can be confused with [[scabies]] or [[lichen planus]].
*   **Vesicular and bullous eruptions**.
*   **Drug-induced Pityriasis rosea:** Eruptions mimicking the disease can be triggered by drugs such as [[captopril]], [[imatinib]], [[Interferons|interferon]], ketotifen, arsenicals, gold, bismuth, clonidine, [[barbiturates]], and the [[BCG vaccine]].

### Histopathology
A skin biopsy is usually not required but, if performed, reveals:
*   Mild acanthosis and focal parakeratosis.
*   Extravasation of [[Red Cells|erythrocytes]] into the [[epidermis]].
*   Spongiosis (intercellular edema) is prominently seen in acute cases.
*   A mild perivascular infiltrate of [[lymphocytes]] in the dermis.

### Differential Diagnosis

Table outlining the key distinguishing features of diseases mimicking Pityriasis rosea:

| Disease | Key Differentiating Features |
| :--- | :--- |
| **[[Syphilis\|Secondary syphilis]] (Circinate syphilides)** | History of sexual exposure; presence of a primary chancre; uniform lesion size with a brownish tint; prominent lymphadenopathy; involves mucous membranes, palms, and soles; positive treponemal tests and nontreponemal tests. |
| **[[Tinea corporis]]** | Rarely so widespread; positive potassium hydroxide examination (KOH mount) showing fungal hyphae; positive culture on Sabouraud agar. |
| **[[Pityriasis versicolor]]** | Asymptomatic, hypopigmented or fawn-colored macules; "lady's bathing suit" distribution; positive KOH showing "spaghetti and meatballs" appearance of *[[Malassezia furfur]]*. |
| **Pityriasis lichenoides et varioliformis acuta (PLEVA) or Chronic parapsoriasis** | Should be strongly suspected if the lesions fail to resolve after 8 to 12 weeks. |
| **[[Seborrheic dermatitis]]** | Lesions typically favor the scalp, eyebrows, sternal, and interscapular regions; covered with greasy, yellow scales. |

### Management
*   **First-line / General measures:** The condition is normally self-limiting; hence, patient counseling and reassurance are the mainstays of management.
*   **Symptomatic relief:** For patients experiencing significant pruritus, Corticosteroids can be prescribed.
*   **Refractory/Severe cases:** If the eruption is extensive or non-responsive, [[phototherapy]] (such as narrow-band UVB) can be utilized.

***

**Mnemonic to remember the features of Pityriasis Rosea:**
**C-H-R-I-S-T-M-A-S**
**C**ollarette of scales
**H**erald patch (Mother patch)
**R**ibs (lesions run parallel to them)
**I**nverse variant exists
**S**elf-limiting (6-8 weeks)
**T**runk and proximal extremities affected
**M**acules/papules that are oval
**A**symptomatic mostly, or mild pruritus
**S**pares the face, palms, and soles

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
