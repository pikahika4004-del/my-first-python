apple_price=150
money=1500
input_count=input('購入するりんごの個数：')
count=int(input_count)
total_price=apple_price*count

print('購入するりんごの個数は'+str(count)+'です')
print('支払い金額は'+str(total_price)+'です')

if money>total_price:
    print('りんごを'+str(count)+'個買いました')
    print('残金は'+str(money-total_price)+'円です')

elif money==total_price:
    print('りんごを'+str(count)+'個買いました')
    print('財布が空になりました')

else:
    print('お金が足りません')
    print('りんごを買えませんでした')