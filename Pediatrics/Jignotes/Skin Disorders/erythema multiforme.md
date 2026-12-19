---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 531
---

# erythema multiforme

### Erythema Multiforme (EM)

**Definition**
Erythema multiforme is an acute, self-limiting hypersensitivity reaction of the skin and mucous membranes. 

**Etiology and Triggers**
The condition is often triggered by an immunological reaction to an antigen. In up to 50% of cases, no specific cause is identified (idiopathic erythema multiforme). Known triggers include:
*   **Infections (Most Common):**
    *   [[Herpes simplex virus]] (HSV) is the most frequently implicated infectious trigger. 
    *   [[Mycoplasma pneumoniae]].
*   **Medications:** Various drugs can precipitate the hypersensitivity reaction.

**Classification**
It is clinically divided into two main subtypes based on the severity and the extent of mucosal involvement:
*   **[[Erythema Multiforme|Erythema multiforme minor]]:** Typically a milder disease, affecting primarily the peripheral limbs with no or minimal mucosal involvement.
*   **Erythema multiforme major:** A more severe form characterized by significant mucosal lesions and constitutional symptoms. Severe manifestations involving the eyes, oral cavity, nasal mucosa, and anogenital regions can overlap with [[Stevens-Johnson syndrome]].

**Clinical Features**
*   **Cutaneous Lesions:**
    *   The rash is dramatic with a sudden onset, typically appearing in a single crop.
    *   Initial lesions may include macules, vesicles, and urticarial elements.
    *   **Hallmark Sign:** The **target lesion** (or iris lesion). These are red 1–2 cm macules characterized by three concentric rings: a central dusky erythema (sometimes purpuric or surmounted by a bulla), surrounded by a pale edematous ring, which is in turn surrounded by an erythematous halo.
    *   **Distribution:** Symmetrical involvement, predominantly on the acral parts (upper and lower extremities, including the palms and soles), and the face.
*   **Mucosal Lesions (EM Major):**
    *   Painful buccal erosions.
    *   Hemorrhagic crusts on the lips.
*   **Constitutional Symptoms:**
    *   Often accompany EM major and include [[fever]], malaise, and arthralgia.

> [!warning] Diagram Alert
> Illustration showing the characteristic three concentric zones of a target lesion in erythema multiforme
> [!warning] Diagram Alert
> Clinical photograph of hemorrhagic crusts on the lips and typical target lesions on the palms

**Differential Diagnosis**
*   **[[Urticaria]]:** Giant urticarial plaques may clear from the center as they resolve, leaving rings that can clinically mimic the target lesions of erythema multiforme.
*   **Stevens-Johnson syndrome (SJS):** Historically considered on a spectrum with EM major, featuring more profound systemic toxicity and extensive mucosal involvement.

**Management and Treatment**
The condition usually resolves spontaneously within 2 to 6 weeks (mild cases may clear in 1 to 2 weeks). Management depends on the severity:
*   **Mild Cases (EM minor):**
    *   Treatment is primarily symptomatic.
    *   [[Paracetamol]] and other simple [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] for pain and fever relief.
*   **Severe Cases (EM major):**
    *   Hospital admission may be required for severe mucosal involvement to maintain hydration and provide supportive care.
    *   Systemic [[Topical and Systemic Corticosteroids|corticosteroids]] may be used in severe inflammatory cases.
*   **Directed Therapy:**
    *   Immediate cessation of any suspected offending medications.
    *   Treatment of the underlying infection, if identified.
    *   **Recurrent EM:** Often associated with latent HSV; suppressive antiviral therapy with oral [[acyclovir]] is highly effective in speeding recovery and preventing recurrences.

**Mnemonic**
To remember the key features of Erythema Multiforme, think of **TARGETS**:
*   **T**arget lesions (hallmark 3 concentric rings)
*   **A**cral distribution (palms and soles are commonly involved)
*   **R**eaction (acute hypersensitivity)
*   **G**roup of viruses (Herpes simplex virus is the #1 trigger)
*   **E**rythematous halo (the outer ring of the characteristic lesion)
*   **T**wo to six weeks (the typical time it takes for resolution)
*   **S**tevens-Johnson Syndrome (the severe mucosal form/primary differential)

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
