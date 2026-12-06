from build_briefs import write_briefs
EXTRA={
'ev71-cns-complications':('EV71：Polio-like radiculomyelitis','單一疾病','脊髓橫斷前角＋馬尾腹側神經根兩個大圖；文字少但定位清楚',[
'前角：可見同側anterior horn cells受累。[^1]','MRI：前角T2高訊號與強化。[^1]','合併radiculomyelitis：馬尾腹側神經根可增厚、強化。[^1]']),
'glutaric-aciduria-type1':('Glutaric aciduria type 1','單一疾病','外側裂寬大與基底核異常示意；不作BESS絕對排除',[
'遺傳：autosomal recessive。[^1]','形態：外側裂寬大（wide operculae）。[^1]','基底核：可見異常高訊號。[^1]','病程：早期macrocephaly，晚期atrophy。[^1]','重症嬰兒：可有髓鞘化延遲。[^1]']),
'fahr-disease':('Fahr disease：影像提示','單一疾病','CT風格示意雙側對稱基底核鈣化；不指定固定MRI訊號',[
'CT：雙側對稱基底核鈣化。[^1]','臨床：通常30–60歲出現症狀。[^1]','例外：亦有infantile form的病例報告。[^1]']),
'npsle-imaging':('NPSLE：影像表現','單一疾病','三格非特異表現＋免疫抑制感染鑑別底欄',[
'可見新發梗塞。[^1]','可見局部高訊號病灶。[^1]','可見廣泛可逆性白質變化。[^1]','陷阱：SLE病人的腦膿瘍應考慮感染等其他病因，不直接歸為NPSLE本身。[^1]']),
'otosclerosis':('Otosclerosis：Fenestral vs retrofenestral','DDx','顳骨相同切面兩欄，只標oval window與cochlear capsule位置',[
'Fenestral：最常見型，位於oval window周圍。[^1]','Fenestral：局部可呈lucent／sclerotic病灶。[^1]','Retrofenestral：累及cochlear capsule，呈耳蝸周圍halo。[^1]','關聯：retrofenestral通常伴fenestral病變，很少單獨出現。[^1]']),
'spontaneous-skull-base-cephalocele':('Spontaneous skull-base cephalocele','單一疾病','外側蝶竇氣化與薄骨壁、腦膜腦膨出示意',[
'情境：肥胖、中年女性與IIH相關。[^2]','解剖：蝶竇過度氣化、骨壁菲薄。[^2]','可見：自發性外側蝶骨meningoencephalocele。[^1][^2]','伴隨線索：empty sella、optic nerve sheath abnormalities可提示IIH。[^1]'])
}
if __name__=='__main__':write_briefs(EXTRA)
