---
status: pending
tags: []
subject: Pediatrics
topic: Hematological Disorders
up: 300
---

# Immune thrombocytopenic Purpura

### Immune Thrombocytopenic Purpura (ITP)

**Immune Thrombocytopenic Purpura** (ITP), also known as Idiopathic Thrombocytopenic Purpura, is an **autoimmune disease** and the most common cause of true childhood **[[Drug Induced Thrombocytopenia|thrombocytopenia]]**. It is characterized by the immune-mediated peripheral destruction of **[[platelets]]** in an otherwise healthy child. 

#### Etiology and Pathogenesis
*   **Pathophysiology**: Autoantibodies are formed against platelet surface antigens, leading to their accelerated destruction in the reticuloendothelial system, particularly the spleen.
*   **Triggers**: The condition is frequently preceded by a non-specific viral **upper respiratory tract infection** or other common childhood viral illnesses. Less commonly, it may occur following immunizations.

#### Clinical Features
*   **Epidemiology**: The peak age of onset is between 2 and 4 years. The male-to-female ratio is 1:1 in the acute form.
*   **Presentation**: 
    *   Sudden onset of easy bruising and bleeding in a previously well child.
    *   Widespread **petechiae**, **[[Hemorrhagic Disorders|purpura]]**, and **ecchymoses** over the skin.
    *   Mucosal bleeding, such as **[[Vitamin K|epistaxis]]** (nosebleeds), bleeding gums, or **[[hematuria]]**.
    *   Life-threatening bleeds, such as gastrointestinal or central nervous system (**intracranial hemorrhage**), are extremely rare (occurring in about 1% of cases).
*   **Physical Examination**:
    *   The child appears remarkably well, contrasting with the dramatic purpuric rash.
    *   *Crucial negative findings*: There is typically **no [[Chronic Liver Disease|hepatosplenomegaly]]** and **no lymphadenopathy**. The spleen may occasionally be palpable but is never massively enlarged.

#### Classification
| Type | Characteristics |
| :--- | :--- |
| **Acute ITP** | Most common form in childhood. Resolves spontaneously and permanently within 6 months of onset. |
| **Chronic ITP** | Crops of purpura and ecchymosis persist beyond 6 months. Occurs in 10–30% of cases. More frequent in girls and in children over 10 years of age. |

#### Investigations and Diagnosis
There is no specific confirmatory test for ITP; it remains a **diagnosis of exclusion**.
*   **Complete Blood Count (CBC)**:
    *   Isolated low **platelet count**. Spontaneous bleeding typically occurs when the count falls below 10 × 10⁹/L.
    *   **[[Hemoglobin]]** and **white blood cell count** (WBC) are strictly normal (unless there is significant secondary blood loss).
*   **Peripheral Blood Film**: 
    *   Essential to confirm true thrombocytopenia and rule out artifactual platelet clumping.
    *   Shows an absence of platelets but otherwise normal red and white blood cell morphology.
*   **Bone Marrow Examination**:
    *   *Findings*: Shows increased or normal numbers of normal **megakaryocytes**, with normal erythropoiesis and myelopoiesis.
    *   *Indications*: Not routinely required for typical cases. It is indicated if:
        1. There is an atypical presentation (e.g., organomegaly, lymphadenopathy).
        2. There are abnormalities in the blood film other than isolated thrombocytopenia.
        3. **Before initiating corticosteroid therapy**: This is critical because **[[Topical and Systemic Corticosteroids|corticosteroids]]** can temporarily mask the signs of **aleukemic leukemia**, which may also present with isolated thrombocytopenia.

#### Differential Diagnosis
When evaluating a child with purpura and thrombocytopenia, consider:
*   **Aleukemic leukemia** (rule out via bone marrow if atypical signs are present)
*   **[[Aplastic anemia]]** (presents with pancytopenia)
*   **Meningococcal septicemia** (child is highly toxic and unwell)
*   **[[Systemic Lupus Erythematosus]]** (SLE)
*   **[[Hemolytic Uremic Syndrome]]** (HUS)
*   **Disseminated Intravascular Coagulation** (DIC)
*   **Neonatal Alloimmune Thrombocytopenia** (NAITP) (in the newborn period)

#### Management
The guiding principle of ITP management is to **treat the patient and the bleeding, not just the platelet count**. 
*   **Conservative Management**: Most acute cases resolve spontaneously over days to weeks and can be safely managed with observation and avoidance of trauma/contact sports.
*   **Medical Therapy**: Considered for children with significant bleeding and/or a platelet count below 30 × 10⁹/L.
    *   **Corticosteroids**: Oral **[[prednisolone]]** (e.g., 2 mg/kg/day) can accelerate the rate of recovery. It should not be continued for longer than 14 days, regardless of the response, to avoid side effects.
    *   **[[Immunoglobulins|Intravenous Immunoglobulin]]** (IVIG): Can cause a rapid, albeit often transient, rise in the platelet count. Useful when a rapid increase in platelets is needed.
    *   **[[Tranexamic acid]]**: An antifibrinolytic agent that can be used to reduce the severity of mucosal hemorrhage, particularly in chronic cases.
*   **Emergency Treatment (Life-Threatening Bleeding)**:
    *   **Platelet transfusions** are generally avoided because transfused platelets are rapidly destroyed by the circulating autoantibodies, providing only a transient response. They are strictly reserved for severe, life-threatening hemorrhages (e.g., intracranial bleed), usually given alongside IVIG and high-dose steroids.
*   **Management of Chronic/Refractory ITP**:
    *   **[[Splenectomy]]**: May be considered for persistent, severe disease with repeated acute bleeding episodes. It permanently normalizes platelet counts in about 80% of cases but carries lifelong infection risks.
    *   **Immunosuppressive/Biologic agents**: Drugs such as **[[rituximab]]**, **[[azathioprine]]**, **[[cyclophosphamide]]**, **cyclosporin**, and **[[vincristine]]** may be trialed in refractory cases.

#### Prognosis
*   The overall prognosis for childhood ITP is excellent. 
*   The vast majority achieve spontaneous remission within 6 months. 
*   Treatment does not reduce the risk of developing the chronic form of the disease.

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
