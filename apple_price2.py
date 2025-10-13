money=1500
items={'apple':200, 'banana':100, 'orange':150, 'grape':300,}
for item_name in items:
    print('--------------------------------------------')
    print('財布には'+str(money)+'円あります')
    print(item_name+'は'+str(items[item_name])+'円です')

    input_count=input('購入する'+item_name+'の個数を入力してください：')
    print('購入する'+item_name+'の個数は'+input_count+'個です')

    count=int(input_count)
    total_price=items[item_name]*count
    print('支払い金額は'+str(total_price)+'円です')

    if money>=total_price:    
        print(item_name+'を'+input_count+'個買いました')
        money-=total_price
    
    if money==total_price:
        print('財布が空になりました')    
        break
    
    else:
        print('お金が足りません')
        print(item_name+'を買えませんでした')

print('残金は'+str(money)+'円です')