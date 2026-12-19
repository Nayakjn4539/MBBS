---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 927
---

# Psoriasis

### Overview and Clinical Presentation
Psoriasis is a common chronic autoimmune disease that primarily affects the skin, characterized by the development of well-demarcated, erythematous plaques covered with silvery, parakeratotic scales. It is a condition of increased epidermal turnover and inflammation. 

### Classical Clinical Signs
Two extremely important eponymous signs are classically associated with the physical examination of Psoriasis:
*   **[[Psoriasis|Auspitz's sign]]**: When the superficial silvery scale is peeled off or removed, it reveals multiple pinpoint bleeding spots. This happens because the underlying blood vessels in the elongated dermal papillae are congested and covered only by a very thin layer of [[epidermis]].
*   **Koebner phenomenon**: The appearance of new psoriatic skin lesions at sites of local physical trauma or scratching.

---

### Histopathological Features
The microscopic diagnosis of Psoriasis rests on a highly characteristic set of epidermal and dermal alterations. 

> [!warning] Diagram Alert
> microscopic structure of psoriasis showing regular elongation of rete ridges, absent granular layer, parakeratosis, munro microabscesses, and dilated capillaries in dermal papillae

#### 1. Epidermal Changes
*   **Parakeratosis**: There is marked and prominent parakeratosis (retention of nuclei in the stratum corneum) making up the classic silvery scales. 
*   **Absence of granular cell layer**: The stratum granulosum is characteristically absent or markedly diminished.
*   **Regular Acanthosis**: The epidermis shows uniform and regular downgrowth of the rete ridges to almost the exact same dermal level. The lower portions (tips) of these rete ridges are often thickened, giving them a test-tube or club-shaped appearance.
*   **Suprapapillary Thinning**: There is marked thinning of the epidermal cell layer (the stratum malpighii) directly overlying the tips of the dermal papillae.

#### 2. Dermal Changes
*   **Dermal Papillae**: There is notable elongation and oedema of the dermal papillae, along with broadening of their tips.
*   **Vascular Changes**: The blood vessels within these elongated dermal papillae are prominent, dilated, and prone to bleeding (which forms the anatomical basis for Auspitz's sign).

#### 3. Inflammatory Infiltrates (Microabscesses)
Neutrophil infiltration into the epidermis is a hallmark of active Psoriasis, forming two specific types of micro-collections:
*   **Munro microabscesses**: Small aggregates of neutrophils located high up within the parakeratotic stratum corneum (horny layer).
*   **Pustules of Kogoj**: Small aggregates of neutrophils found slightly deeper, within the spongiotic superficial epidermis.

---

### Summary Table of Microscopic Findings

| Location | Pathological Finding |
| :--- | :--- |
| **Stratum Corneum** | Prominent parakeratosis; presence of Munro microabscesses |
| **Stratum Granulosum** | Absent or severely diminished |
| **Stratum Spinosum** | Spongiosis with presence of Pustules of Kogoj |
| **Overall Epidermis** | Regular acanthosis with thickened, even rete ridges; Suprapapillary thinning |
| **Dermal Papillae** | Elongated, oedematous with broadened tips; contain dilated and bleeding blood vessels |

---

### 🧠 Fun Mnemonic to remember the Histopathology of Psoriasis!

To easily remember the core histological features of Psoriasis for your exams, just remember that the skin sets up a **"CAMP"**:

*   **C** – **C**lubbed and regular rete ridges (Regular acanthosis)
*   **A** – **A**bsent granular cell layer / **A**uspitz's sign
*   **M** – **M**unro microabscesses
*   **P** – **P**arakeratosis & **P**ustules of Kogoj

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
