---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 44
---

# Epidermolysis Bullosa Acquisita

### Epidermolysis Bullosa Acquisita (EBA)

Epidermolysis bullosa acquisita (EBA) is a chronic, autoimmune vesiculobullous disorder that belongs to the spectrum of noninherited immunobullous disorders. Unlike the genetic forms of epidermolysis bullosa, EBA is acquired and is driven by an autoantibody-mediated attack on the structural integrity of the skin's basement membrane zone.

#### Pathogenesis and Immunology
*   **Target Antigen:** EBA is mediated by circulating autoantibodies directed specifically against type VII collagen. 
*   **Cellular Involvement:** The induction of this autoimmune response is complex. Experimental models demonstrate that [[B cells]], [[dendritic cells]], and [[macrophages]] are all required to induce the autoreactive CD4 helper T cell response that drives the disease.
*   **Tissue Damage:** The ultimate tissue destruction and blistering are driven by autoantibodies that trigger neutrophil activation.

> **Mnemonic:** **EBA** 
> **E**nteropathy associated (Inflammatory Bowel Disease)
> **B**asement membrane zone attack
> **A**utoantibodies against type VII collagen

#### Clinical Associations
*   EBA is known to have a significant clinical association with [[inflammatory bowel disease]] (IBD). Patients presenting with EBA should be thoroughly reviewed for gastrointestinal symptoms.

#### Diagnostic Investigations
Accurate diagnosis relies heavily on specialized immunopathological testing, as EBA clinically mimics other subepidermal blistering disorders.

*   **Enzyme-Linked Immunosorbent Assay (ELISA):** Routine serological diagnosis can be achieved via ELISA. This test detects serum levels of anti-type VII collagen antibodies. Importantly, the serum levels of these antibodies directly correlate with the clinical severity of the skin lesions.
*   **Direct Immunofluorescence (DIF):** DIF is critical for diagnosis. To differentiate EBA from pemphigoid (which can also present with subepidermal blistering and linear basement membrane deposits), a specific serration pattern analysis is utilized. EBA displays a distinct serration pattern (often referred to in comparative pattern analysis as "u-serration" versus "n-serration").
*   **Histopathology:** Routine histology shows a subepidermal blister, but it is histopathologically and immunopathologically identical to the bullous lesions of lupus erythematosus (BLE).

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic algorithm for subepidermal blistering diseases, comparing DIF serration patterns between EBA and Bullous Pemphigoid

#### Differential Diagnosis

| Feature | Epidermolysis bullosa acquisita | Bullous lesions of lupus erythematosus (BLE) | [[Bullous pemphigoid]] |
| :--- | :--- | :--- | :--- |
| **Target Antigen** | Type VII collagen | Type VII collagen | BP180 and BP230 |
| **Histopathology** | Subepidermal blister | Subepidermal blister (Identical to EBA) | Subepidermal blister with eosinophils |
| **DIF Pattern** | Linear deposition (specific serration pattern) | Linear deposition | Linear deposition (distinct serration pattern from EBA) |
| **Response to [[Dapsone]]** | Usually ineffective | Dramatically responsive | Variable/Adjunct |

*Note: Because EBA and BLE share the same target antigen (type VII collagen), they appear identical on standard histopathology and immunofluorescence. Clinical context and therapeutic response are key to distinguishing them.*

#### Treatment and Management
Management of EBA can be notoriously difficult, and therapies must be aggressive enough to halt autoantibody-mediated tissue damage.

*   **Corticosteroids:** Systemic agents such as methylprednisolone are utilized because they block autoantibody-induced tissue damage primarily by inhibiting neutrophil activation.
*   **Biologic Therapy:** Targeted therapy using [[rituximab]] (an anti-CD20 monoclonal antibody) has proven to be a successful treatment for achieving remission in EBA patients. 
*   **Ineffective Therapies:** While dapsone is a highly effective, first-line dramatic therapy for the identical-appearing bullous lesions of lupus erythematosus, it is usually ineffective in treating EBA.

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
