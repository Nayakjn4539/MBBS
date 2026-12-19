---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 516
---

# Alopecia Areata

Alopecia areata is a skin-specific autoimmune disease caused by an inappropriate immune response directed against hair follicle associated antigens. It is identified as the most common cause of non-scarring alopecia (hair loss without scarring) in children. 

#### **Clinical Features**
*   **Lesion Morphology**: Presents as discoid areas of non-inflammatory, non-cicatricial alopecia. 
*   **Hair Characteristics**: The presence of marginal **exclamation-mark hairs** at the periphery of the bald patches is highly characteristic. In these hairs, the base of the hair tapers towards the scalp, making them easily pluckable.
*   **Common Sites of Involvement**: The scalp, eyelashes, and eyebrows are most frequently affected.
*   **Nail Changes**: Fine nail pitting and thinning of the nail plate may occasionally be observed.

> [!warning] Diagram Alert
> illustration showing the visual difference between focal alopecia areata, ophiasis, alopecia totalis, and alopecia universalis, alongside a magnified view of characteristic exclamation-mark hairs

#### **Clinical Subtypes**
Based on the extent and distribution of hair loss, alopecia areata is classified into distinct patterns:
*   **Ophiasis**: Characterized by a band-like pattern of alopecia occurring specifically at the periphery of the scalp.
*   **Alopecia totalis**: Characterized by total alopecia (complete hair loss) exclusively on the scalp.
*   **Alopecia universalis**: The most severe form, characterized by the total loss of terminal hair across the entire body, including the scalp, eyebrows, eyelashes, and beard.

#### **Associations**
Alopecia areata is known to be associated with other autoimmune conditions and systemic states:
*   [[Vitiligo]]
*   [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]
*   Atopy

#### **Differential Diagnosis**
It is crucial to differentiate alopecia areata from other causes of hair loss:
*   **Traumatic hair loss**: Often due to mechanical traction, such as the use of tight hair bands.
*   **Scarring alopecia**: Conditions like [[tinea capitis]] (scalp ringworm) which characteristically present with scarring, unlike the non-scarring nature of alopecia areata.

#### **Course and Prognosis**
*   **Spontaneous Recovery**: The majority of affected children recover completely, and spontaneous remission is very common.
*   **Hair Regrowth**: Initially, the regrowing hairs may appear grey, but they typically regain their normal color over a period of time. 

**Mnemonic for Poor Prognostic Factors in Alopecia Areata:**
Remember **"COW-A"** to recall the features associated with a poorer prognosis:
*   **C**hildhood onset
*   **O**phiasis pattern
*   **W**idespread alopecia
*   **A**topy association

#### **Management and Treatment**
While the exact value of treatment can sometimes be uncertain due to the high rate of spontaneous recovery, interventions are often initiated based on the disease's severity, duration, and progression. 

| Clinical Severity | Management Options |
| :--- | :--- |
| **Single or a few lesions (< 6 months duration)** | Observe closely; spontaneous recovery is common. |
| **Single or a few lesions (> 6 months duration) OR rapid progression** | • [[Corticosteroids\|Topical corticosteroids]] <br> • Intradermal steroid injection / Intralesional triamcinolone <br> • Topical minoxidil (2–5%) <br> • Topical psoralens and ultraviolet A ([[Psoriasis\|PUVA]] / PUVA sol). |
| **Extensive lesions** | • Oral corticosteroids. |
| **Rapid progress** | • Oral PUVA / PUVA sol <br> • Induction of [[allergic contact dermatitis]] utilizing diphencyprone. |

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
