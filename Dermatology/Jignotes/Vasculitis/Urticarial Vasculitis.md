---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 171
---

# Urticarial Vasculitis

### Pathogenesis and Etiology
Urticarial vasculitis is a clinicopathologic entity primarily induced by a type III hypersensitivity reaction, which is mediated by the deposition of immune complexes within the walls of cutaneous blood vessels. In some instances, a [[type II hypersensitivity]] (cytotoxic) reaction may also be incriminated. The subsequent vascular damage leads to the extravasation of red blood corpuscles from the damaged vessels into the surrounding dermis. 

**Common Triggers:**
*   **Medications**: Drug-induced vasculitis can frequently manifest as urticarial vasculitis. Common pharmacological triggers include:
    *   *NSAIDs*: [[Aspirin (Acetyl Salicylic Acid)|Salicylates]], phenylbutazone, [[indomethacin]].
    *   *Diuretics*: [[High Ceiling Diuretics|Frusemide]] (furosemide), [[hydrochlorothiazide]].
    *   *Antimicrobials*: [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]], [[sulfonamides]], [[tetracyclines]], [[ampicillin]], [[erythromycin]].
    *   *Others*: Allopurinol, [[BCG vaccine]], [[D-penicillamine]], thiouracil derivatives, [[phenytoin]].
*   **Systemic Conditions**: It can be associated with [[Dermatological Signs#Connective Tissue Diseases|connective tissue diseases]] (such as [[systemic lupus erythematosus]]), [[hepatitis C]] (often alongside mixed cryoglobulinemia), [[ulcerative colitis]], and malignancies like [[non-Hodgkin lymphoma]].

### Clinical Features
The hallmark of urticarial vasculitis is the presence of urticarial wheals or plaques that clinically resemble standard [[urticaria]] but exhibit distinct behavioral differences.

*   **Duration**: The lesions of urticarial vasculitis persist significantly longer than standard urticarial wheals. 
*   **Morphology**: Because the condition involves actual vascular damage and extravasation of red blood corpuscles, the lesions may leave behind residual [[Hemorrhagic Disorders|purpura]] or hyperpigmentation as they resolve, unlike the evanescent wheals of simple urticaria. 

> [!warning] Diagram Alert
> Clinical photograph comparing an evanescent, pale-centered wheal of classic urticaria with the purpuric, longer-lasting, deep-red plaque of urticarial vasculitis.

### Hypocomplementemic Urticarial Vasculitis Syndrome (HUVS)
Hypocomplementemic urticarial vasculitis syndrome is a severe, systemic variant of the disease characterized by low serum complement levels and the presence of anti-C1q autoantibodies. It is associated with significant internal organ involvement and specific complications. 

**Key Systemic Associations of HUVS:**
*   **Pulmonary**: Precocious emphysema.
*   **Musculoskeletal**: Jaccoud's arthropathy (a non-erosive deforming arthritis).
*   **Cardiac**: [[Valvular heart disease]].
*   **Renal**: Renal involvement (often glomerulonephritis).

> **Mnemonic for HUVS Systemic Features:**
> Remember that HUVS requires you to **P**ay **R**eal **A**ttention to **V**essels:
> **P**ulmonary (precocious emphysema)
> **R**enal (renal involvement)
> **A**rthropathy (Jaccoud's arthropathy)
> **V**alvular (valvular heart disease)

### Diagnostic Comparison

| Feature | Classic Urticaria | Urticarial Vasculitis |
| :--- | :--- | :--- |
| **Pathophysiology** | Dermal edema (histamine release) | Type III hypersensitivity (vessel inflammation) |
| **Duration of individual lesions** | Evanescent (resolves quickly) | Lasts longer than standard wheals |
| **Resolution** | Resolves without a trace | May leave residual purpura due to RBC extravasation |
| **Systemic Symptoms** | Usually absent | May feature joint, lung, or kidney involvement (especially in HUVS) |

### Management and Treatment
Treatment strategies are dictated by disease severity, presence of systemic involvement, and underlying triggers.

*   **Trigger Avoidance**: Immediate discontinuation of any suspected offending drugs. 
*   **Systemic Therapy**:
    *   *Corticosteroids*: High-dose glucocorticoids are often required to rapidly control inflammation.
    *   *Immunosuppressive agents*: [[Azathioprine]] and [[cyclophosphamide]] are utilized, particularly in cases with systemic involvement like precocious emphysema or cardiac issues.
    *   *Biologics*:
        *   **[[Rituximab]]**: Effective in refractory cases, such as those complicated by ulcerative colitis.
        *   **Canakinumab**: An IL-1β inhibitor showing efficacy in open-label studies for urticarial vasculitis.
    *   *[[Immunoglobulins|Intravenous immunoglobulin]] (IVIG)*: Indicated in severe or refractory cases, including those associated with non-Hodgkin lymphoma.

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
