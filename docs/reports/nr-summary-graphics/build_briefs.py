from pathlib import Path
import re,json,hashlib
BRIEFS={
'capillary-telangiectasia':('CNS capillary telangiectasia','單一疾病','橋腦位置小圖＋淡強化與SWI低訊號的並列示意',[
'部位：以橋腦最常見。[^1][^3]','組織：擴張微血管間夾雜正常腦實質。[^1]','臨床：多為無症狀、偶然發現。[^1]','對比後 T1：淡淡點狀／花邊狀強化。[^1][^3]','SWI／GRE：磁敏感訊號降低；SWI較敏感。[^3]']),
'central-neurocytoma':('Central neurocytoma','單一疾病','腦室示意突出透明隔與Monro孔；旁列鈣化、多囊與MRS',[
'族群：好發年輕成人的腦室內腫瘤。[^1][^2]','位置：側腦室、Monro孔附近，常附著透明隔。[^2]','形態：多囊狀，呈 bubbly／Swiss-cheese 外觀。[^2]','影像：鈣化常見；強化程度可變，可能合併水腦。[^1][^2]','MRS：glycine（3.55 ppm，長TE）＋choline；不是glutamine。[^1][^2]']),
'empty-sella':('Empty sella','單一疾病','蝶鞍冠狀示意：CSF、被壓扁垂體、鞍膈與漏斗',[
'機轉：CSF經不全的鞍膈（diaphragma sellae）疝入蝶鞍。[^1][^2]','MRI：鞍內訊號與CSF相同，垂體被壓扁。[^1]','殘餘垂體：仍可正常強化。[^1][^2]','骨性蝶鞍：可擴大或重塑。[^1]','提示：常為偶然發現；部分與IIH相關。[^1][^2]']),
'optic-nerve-sheath-meningioma':('Optic nerve sheath meningioma','單一疾病','中央視神經旁兩條強化軌道；不得畫成神經本身實質腫大',[
'MRI：沿視神經鞘的雙軌強化（tram-track sign）。[^1][^2]','CT：可見腫瘤內鈣化。[^1][^2]','影像評估：注意管內段及顱內延伸。[^2]','DDx：視神經膠質瘤為梭形膨大，神經與腫瘤不易分辨。[^2]']),
'eac-exostoses':('外耳道骨性病灶：Exostoses vs osteoma','DDx','兩欄同一外耳道剖面，比較寬基底多發與有蒂單發',[
'Exostoses：又稱surfer’s ear，與反覆冷水暴露相關。[^1][^2]','Exostoses：多發、常兩側、寬基底／環繞性骨增生。[^1][^2]','Exostoses：可造成不同程度外耳道狹窄。[^1][^2]','Osteoma：典型單側、單發、局部有蒂（pedunculated）。[^1]']),
'hypothalamic-hamartoma':('Hypothalamic hamartoma','單一疾病','下視丘矢狀示意與sessile/pedunculated兩種形態；突出不強化',[
'位置：連接tuber cinereum，位於乳頭體與漏斗之間。[^1]','形態：可為sessile（無柄）或pedunculated（有柄）。[^1]','較大sessile：與gelastic seizures（大笑性癲癇）相關。[^1]','較小pedunculated：與中樞性性早熟相關。[^1]','關鍵影像：注射對比劑後無強化。[^1][^2]']),
'metachromatic-leukodystrophy':('Metachromatic leukodystrophy','單一疾病','對稱白質示意保留皮質下U-fibers並顯示虎斑紋，不畫成病人MRI',[
'病因：arylsulfatase A缺乏的溶酶體儲積疾病。[^1]','MRI：白質T2高訊號，可見tigroid pattern（虎斑紋）。[^1][^2]','紋理來源：小靜脈周圍白質相對保留。[^1]','U-fibers：皮質下U型纖維通常保留。[^1][^2]','額外考點：sulfatide沉積於膽囊壁，可有膽囊炎。[^1]']),
'pelizaeus-merzbacher-disease':('Pelizaeus–Merzbacher disease','單一疾病','四格病因臨床MRI與時間軸；不增加數值',[
'遺傳：X-linked，與PLP1異常相關。[^1]','臨床：嬰兒期眼球震顫、肌張力低下，之後可見共濟失調。[^1]','MRI：髓鞘生成不足（hypomyelination），T1低、T2高訊號。[^1]','觀念：連續影像呈髓鞘化持續延遲／停滯；與已成熟髓鞘脫失不同。[^1]']),
'hepatic-encephalopathy-manganese-deposition':('基底核T1高訊號：Manganese vs gadolinium','DDx','兩欄核團位置示意，蒼白球共通、齒狀核於釓欄突出',[
'Manganese：慢性肝病、門體分流或TPN情境。[^1][^2]','Manganese：雙側蒼白球為主，可及黑質／中腦；T1高訊號。[^1][^2]','Gadolinium：多次線性Gd對比劑後，典型齒狀核＋蒼白球。[^1]','陷阱：氨是肝性腦病變神經毒素，但不是造成此T1高訊號的沉積物。[^1]']),
'head-melanoma-mri-signal':('Melanoma：Melanotic vs amelanotic','DDx','兩欄T1與T2示意亮暗對照；底部出血警示',[
'Melanotic：典型T1高、T2低訊號。[^1][^2]','機轉：黑色素順磁性效應造成T1與T2縮短。[^1][^2]','Amelanotic：T1低至等、T2高至等訊號，表現非特異。[^1][^2]','陷阱：出血也可使T1高／T2低，不能只歸因黑色素。[^2]'])
}

def write_briefs(data):
 for slug,(title,kind,visual,bullets) in data.items():
  src=Path('vault/concepts')/(slug+'.md'); raw=src.read_bytes(); t=raw.decode('utf-8');defs={m.group(1):m.group(0) for m in re.finditer(r'^\[\^([^\]]+)\]:.*(?:\n[ \t]+.*)*',t,re.M)}
  refs=list(dict.fromkeys(re.findall(r'\[\^([^\]]+)\]', '\n'.join(bullets))))
  assert all(r in defs for r in refs),(slug,refs)
  s=f'---\nsource_concept: "{slug}"\nstatus: draft-for-imagegen\ngraphic_type: "{kind}"\nsource_sha256: "{hashlib.sha256(raw).hexdigest()}"\n---\n\n# {title}\n\n來源：[[concepts/{slug}]]\n\n## 圖中文字\n\n'+'\n'.join('- '+b for b in bullets)+f'\n\n## 圖面構圖\n\n{visual}。繁體中文、保留英文medical terms；示意圖，不模擬真實病例。大字、留白，每格一個辨識重點。不得新增診斷效能、固定百分比、治療建議或未列的影像表現。\n\n## 出處與狀態\n\n本稿從現有概念筆記及其逐項註腳濃縮；保留原編號與原出處文字。既有evidence的verified屬前次流程狀態，並不代表本次已重新讀取所有原始文獻，也不代表醫師已審核生成圖。生成後需逐字核對、醫師覆核。\n\n'+'\n'.join(defs[r] for r in refs)+'\n'
  dest=Path('vault/summary-graphics/briefs')/(slug+'.md');assert not dest.exists(),dest;dest.write_text(s,encoding='utf-8')
if __name__=='__main__':write_briefs(BRIEFS)
